import subprocess
import os

translators = {
    'interpreters': ['python'],
    'compilers': [],
    'python': 'translators/python-3.7.3-embed-amd64/python.exe'
}

def correct_line_separator(string: str):
    line_separators = []
    if '\r\n' in string:
        line_separators.append('\r\n')
        string = string.replace('\r\n', '\n')
    elif '\n\r' in string:
        line_separators.append('\n\r')
        string = string.replace('\n\r', '\n')
    output = {
        'string': string,
        'line_separator_consistency': len(line_separators) != 2
    }
    return output

def ask_for_files(files: list[str], test_number, is_input: bool) -> str:
    if is_input:
        print(f'Select the file which has the correct input for test #{test_number}:')
    else:
        print(f'Select the file which has the correct output for test #{test_number}:')
    for i, file in enumerate(files):
        print(f'{i + 1}. {file}')
    file_number = int(input('Enter the file number: '))
    return files[file_number - 1]

def evaluate_output(solution_output: str, expected_output: str) -> bool:
    print(f'{solution_output = }')
    print(f'{expected_output = }')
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
    print(f'{test_path = }')
    for i in os.listdir(test_path):
        if str(test_number) in i:
            if is_input:
                if 'in' in i.lower() or 'input' in i.lower():
                    if test_path[-1] == '\\':
                        matches.append(test_path + i)
                    else:
                        matches.append(test_path + '\\' + i)
            else:
                if 'out' in i.lower() or 'output' in i.lower():
                    if test_path[-1] == '\\':
                        matches.append(test_path + i)
                    else:
                        matches.append(test_path + '\\' + i)
    if len(matches) == 1:
        return matches[0]
        # test_path + '\\' +
    else:
        return matches

def evaluate_solution(solution_path: str, translator: str, input_path: str, output_path: str):
    # if input and output are in the same directory that must mean that for each input there is one output so we divide
    # by 2 to find how many test cases exist
    if input_path == output_path:
        number_of_tests = int(len(os.listdir(input_path)) / 2)
    else:
        number_of_tests = len(os.listdir(input_path))
    print(number_of_tests)
    cmd = generate_cmd(translator, solution_path)
    tests = {}
    for i in range(1, number_of_tests + 1):
        test_path = generate_test_path(i, input_path, True)
        if type(test_path) != str:
            test_path = ask_for_files(test_path, i, True)
        print(test_path)
        with open(test_path) as test_input:
            test = run_solution(cmd, test_input)
            tests[i] = test
            tests[i]['stdin'] = test_input.read()
            corrected_line_separator = correct_line_separator(tests[i]['stdout'])
            tests[i]['stdout'] = corrected_line_separator['string']
            tests[i]['line_separator_consistency'] = corrected_line_separator['line_separator_consistency']
            output_test_path = generate_test_path(i, output_path, False)
            if type(output_test_path) != str:
                output_test_path = ask_for_files(output_test_path, i, False)
            with open(output_test_path) as expected_output_stream:
                tests[i]['expected_output'] = expected_output_stream.read()
            tests[i]['expected_output'] = correct_line_separator(tests[i]['expected_output'])['string']
            tests[i]['is_correct_output'] = evaluate_output(tests[i]['stdout'], tests[i]['expected_output'])
    
    print(tests)
    return tests
