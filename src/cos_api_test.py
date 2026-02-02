
#!/usr/bin/env python

"""
Description.

This Nagios check script serves as a more sophisticated example that uses
utility functions to guarantee the accuracy of the output and exit code.

Unlike the basic version, this one utilizes command-line parameters to override
the default hard-coded values, thereby enabling more advanced or portable
scripting. Nevertheless, we also supply a basic version suitable for checks that
don't demand parameters.
"""

import argparse
import sys
import time

from typing import NoReturn


from envrihub.cos.catalogue import EposCatalogue
from envrihub.cos.models import Distribution

def main(options: argparse.Namespace) -> NoReturn:
    """
    Provide a main function.

    This function is where you can include all the code related to the check.
    You're free to define additional functions and invoke them whenever necessary.

    In this template, we've generated a random number to illustrate how to call
    the core functions that manage the different states. However, real tests will
    be more intricate and elaborate, but they should adhere to the same fundamental
    structure.

    Arguments:
        options (argparse.Namespace) -- _description_

    Returns:
        NoReturn -- _description_
    """
    start_time = time.time()
    try:
        cos = EposCatalogue(options.url)
        results = list(cos.search(options.query))
        if len(results)>0:

            dist = cos.retrieve_resource(results[0].uid)
            if isinstance(dist, Distribution):
                handle_ok(f"Catalogue search correctly returns Distribution objects in {str(time.time() - start_time)} seconds")
            else:
                handle_warning(f"Catalogue search does not return valid Distribution objects")
        else:
            handle_warning(f"Catalogue search returns no items")
        assert isinstance(dist, Distribution), f"{str(dist)} is not a Distribution object"
    except Exception as e:
        handle_critical(f"Unable to connect to Catalogue\n cause: {str(e)}")


def process_arguments() -> argparse.Namespace:
    """
    Process Arguments.

    This function handles the input from the command line. In this template, we've
    included an illustration of how to retrieve and process fresh warning and
    critical values. All the inputs are stored in the 'options' hash and then passed
    on to main().

    You can add as many fresh inputs as your check requires.

    Returns:
        argparse.Namespace -- _description_
    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(add_help=False, formatter_class=argparse.ArgumentDefaultsHelpFormatter)

    parser.add_argument('-t', '--timeout', help="Probe timeout", type=float, dest="timeout", default=120)
    parser.add_argument('-u', '--url', help="Catalogue isntance URL", type=str, dest="url", default='https://catalogue.envri.eu/')
    parser.add_argument('-q', '--query', help="Text query to send to the catalogue Search API", type =str, dest='query', default='beacon')
    parser.add_argument('-v', '--version', action='version',
                    version='%(prog)s 1.0', help="Show program's version number and exit.")
    parser.add_argument('-h', '--help', action='help', default=argparse.SUPPRESS,
                    help='Hit this before shit hits the fan')
    

    options: argparse.Namespace = parser.parse_args()

    main(options)

# -------------------------------------------------------------------------------- #
# STOP HERE!                                                                       #
# -------------------------------------------------------------------------------- #
# The functions listed below are integral to the template and do not necessitate   #
# any modifications to use this template. If you intend to make changes to the     #
# code beyond this point, please make certain that you comprehend the consequences #
# of those alterations!                                                            #
# -------------------------------------------------------------------------------- #


def handle_ok(message: str = '') -> NoReturn:
    """
    Handle OK.

    If provided with a message, this function will show it with the 'OK' prefix and
    subsequently terminate the script with the requisite exit code of 0.

    Arguments:
        message (str) -- _description_ (default: '')

    Returns:
        NoReturn -- _description_
    """
    if message.strip():
        print(f"OK - {message}")
    sys.exit(0)


def handle_warning(message: str = '') -> NoReturn:
    """
    Handle Warning.

    If provided with a message, this function will show it with the 'WARNING' prefix
    and subsequently terminate the script with the requisite exit code of 1.

    Arguments:
        message (str) -- _description_ (default: '')

    Returns:
        NoReturn -- _description_
    """
    if message.strip():
        print(f"WARNING - {message}")
    sys.exit(1)


def handle_critical(message: str = '') -> NoReturn:
    """
    Handle Critical.

    If provided with a message, this function will show it with the 'CRITICAL' prefix
    and subsequently terminate the script with the requisite exit code of 2.

    Arguments:
        message (str) -- _description_ (default: '')

    Returns:
        NoReturn -- _description_
    """
    if message.strip():
        print(f"CRITICAL - {message}")
    sys.exit(2)


def handle_unknown(message: str = '') -> NoReturn:
    """
    Handle Unknown.

    If provided with a message, this function will show it with the 'UNKNOWN' prefix
    and subsequently terminate the script with the requisite exit code of 3.

    Arguments:
        message (str) -- _description_ (default: '')

    Returns:
        NoReturn -- _description_
    """
    if message.strip():
        print(f"UNKNOWN - {message}")
    sys.exit(3)

# -------------------------------------------------------------------------------- #
# The Core                                                                         #
# -------------------------------------------------------------------------------- #
# This is the entry point of the script.                                           #
# -------------------------------------------------------------------------------- #


if __name__ == "__main__":
    process_arguments()

# -------------------------------------------------------------------------------- #
# End of Script                                                                    #
# -------------------------------------------------------------------------------- #
# This is the end - nothing more to see here.                                      #
# -------------------------------------------------------------------------------- #
