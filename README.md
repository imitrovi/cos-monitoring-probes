# Nagios Probes for the Catalogue of Services

Probes herby defined are loosely based on the NAGIOS (advanced monitoring template)[https://github.com/MonitoringToolbox/nagios-plugin-python-templates/blob/master/src/advanced/advanced.py]

# The probes
Probes are located in the `src`directory.
## Basic API test
The `cos_api_test` probe performs basic test of the search and Distribution object retrieval functionalities.
Aside from the mandatory arguments, it accepts the following two:
+ `url` the root URL for the catalogue instance
+ `query` the query to send to the search API

A usage example would be
```
python cos_api_test.py --url https://catalogue.envri.eu/ --query beacon
```