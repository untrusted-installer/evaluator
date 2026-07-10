import subprocess
import sys

translators = {
    'interpreters': ['python'],
    'compilers': [],
    'python': 'translators/python-3.7.3-embed-amd64/python.exe'
}

# runs solution with test input and catches output, errors and return code
def run_solution(cmd, test_input):
    run_information = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=test_input)
    run_information.wait()
    stdout, stderr = run_information.communicate()
    return_code = run_information.returncode
    return stderr, return_code, stdout

def get_translator_path(translator_name):
    translator_path = translators[translator_name]
    return translator_path

def generate_cmd(translator, solution_path):
    if translator in translators['interpreters']:
        return [get_translator_path(translator), solution_path]
    return # there is no compilers for now
