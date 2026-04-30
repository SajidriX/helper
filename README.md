After downloading, for my program to work, you need to grant it permissions and add it to your configuration files.

1. Add to your configuration files.

Open your shell's configuration file and add the following:

function command_not_found_handler() {

~/path/to/helper.py "$@"
}

You will need to add the path to the helper.py file.

Then grant it permissions:

chmod +x ~/path_to_helper/helper.py

You will need to add the path to the helper.py file.

Fedora (dnf) only.
