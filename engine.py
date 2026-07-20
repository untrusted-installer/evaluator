import subprocess
import os

translators = {
    'interpreters': ['python'],
    'compilers': [],
    'python': 'translators/python-3.7.3-embed-amd64/python.exe'
}

def evaluate_output(solution_output: str, expected_output: str) -> bool:
    if solution_output == expected_output:
        return True
    return False

# runs solution with test input and catches output, errors and return code
def run_solution(cmd: list[str], test_input):
    run_information = subprocess.Popen(cmd, stdin=test_input, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    run_information.wait()
    stdout, stderr = run_information.communicate()
    return_code = run_information.returncode
    return {
        'stdout': stdout.decode('UTF-8'),
        'stderr': stderr.decode('UTF-8'),
        'return_code': return_code
    }

def get_translator_path(translator_name: str) -> str:
    translator_path: str = translators[translator_name]
    return translator_path

def generate_cmd(translator: str, solution_path: str) -> list[str]:
    if translator in translators['interpreters']:
        return [get_translator_path(translator), solution_path]
    return # there is no compilers for now

def generate_test_path(test_number, test_path, is_input: bool):
    matches = []
    for i in os.listdir(test_path):
        if str(test_number) in i:
            if is_input:
                if 'in' in i.lower() or 'input' in i.lower():
                    matches.append(i)
            else:
                if 'out' in i.lower() or 'output' in i.lower():
                    matches.append(i)
    if len(matches) == 1:
        return test_path + '/' + matches[0]
    else:
        return matches

def evaluate_solution(solution_path: str, translator: str, input_path: str, output_path: str):
    # if input and output are in the same directory that must mean that for each input there is one output so we divide
    # by 2 to find how many test cases exist
    if input_path == output_path:
        tests_number = int(len(os.listdir(input_path)) / 2)
    else:
        tests_number = len(os.listdir(input_path))
    cmd = generate_cmd(translator, solution_path)
    tests = {}
    for i in range(1, tests_number + 1):
        test_path = generate_test_path(i, input_path, True)
        if test_path.type == str:
            with open(test_path, 'r') as test_input:
                test = run_solution(cmd, test_input)
                tests[i] = test
                with open(generate_test_path(i, output_path, False), 'r') as expected_output_stream:
                    expected_output_string = expected_output_stream.read()
                tests[i]['correct_output'] = evaluate_output(tests[i]['stdout'], expected_output_string)
        else:
            pass # there is no defined action how to handle when there is no or too many appropriate files found for now
    return tests
