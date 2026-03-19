PYTHON ?= python3.12
VENV := .venv
SPEC := cos-api-test.spec

all: build

check-python:
	@$(PYTHON) --version | grep "Python 3.12" >/dev/null || (echo "Python 3.12 required"; exit 1)

$(VENV)/bin/python: check-python
	$(PYTHON) -m venv $(VENV)
	$(VENV)/bin/python -m pip install --upgrade pip setuptools wheel
	$(VENV)/bin/python -m pip install -r requirements.txt
	$(VENV)/bin/python -m pip install "nuitka[onefile]"

builddeps:
	dnf -y install 'dnf-command(builddep)'
	dnf -y builddep $(SPEC)

build: $(VENV)/bin/python
	$(VENV)/bin/python -m nuitka \
	  --jobs=4 \
	  --standalone \
	  --onefile \
	  --output-dir=build \
	  --include-package=envrihub \
	  --include-package=fsspec.implementations \
	  --include-package=argopy.static \
	  --include-package=argopy.static.assets \
	  --include-package-data=argopy.static \
	  --include-package-data=argopy.static.assets \
	  --include-package=netCDF4 \
	  --include-package-data=netCDF4 \
	  --include-module=netCDF4.utils \
	  --include-package=cftime \
	  --include-package-data=cftime \
	  --include-data-files=src/cos_api_test.py=src/cos_api_test.py \
	  launcher.py

rpm: builddeps build
	rpmbuild -bb $(SPEC) \
	  --define "_topdir $(PWD)/rpmbuild" \
	  --define "_sourcedir $(PWD)" \
	  --define "_builddir $(PWD)/rpmbuild/BUILD" \
	  --define "_rpmdir $(PWD)/rpmbuild/RPMS" \
	  --define "_srcrpmdir $(PWD)/rpmbuild/SRPMS"

clean:
	rm -rf build rpmbuild .venv