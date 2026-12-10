import subprocess


def run_report(user_input):
    return subprocess.call("generate-report " + user_input, shell=True)
