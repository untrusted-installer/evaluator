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

# extends first path with other arguments to make one combination of paths
def extend_path(*args):
    path = args[0]
    for i in range(1, len(args)):
        if path[-1] == '\\':
            path += args[i]
        else:
            path += '\\' + args[i]
    
    return path

# asks user to choose which file is the appropriate for the test
def ask_for_files(files: list[str], test_number, is_input: bool) -> str:
    if is_input:
        print(f'Select the file which has the correct input for test #{test_number}:')
    else:
        print(f'Select the file which has the correct output for test #{test_number}:')
    for i, file_path in enumerate(files):
        print(f'{i + 1}. {file_path}')
    file_number = int(input('Enter the file number: '))
    print()
    
    return files[file_number - 1]

# checks if solution output is equal to expected output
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

# finds appropriate file/files for the test
def generate_test_path(test_number, test_path, is_input: bool):
    matches = []
    for i in os.listdir(test_path):
        if str(test_number) in i:
            
            if is_input:
                if 'in' in i.lower() or 'input' in i.lower():
                    matches.append(extend_path(test_path, i))
            
            else:
                if 'out' in i.lower() or 'output' in i.lower():
                    matches.append(extend_path(test_path, i))
    
    if len(matches) == 1:
        return matches[0]
        # test_path + '\\' +
    else:
        return matches

# coordinates the evaluation
def evaluate_solution(solution_path: str, translator: str, input_directory: str, output_directory: str):
    # if input and output are in the same directory that must mean that for each input there is one output so we divide
    # by 2 to find how many test cases exists
    if input_directory == output_directory:
        number_of_tests = int(len(os.listdir(input_directory)) / 2)
    else:
        number_of_tests = len(os.listdir(input_directory))
    cmd = generate_cmd(translator, solution_path)
    tests = {}
    for i in range(1, number_of_tests + 1):
        input_path = generate_test_path(i, input_directory, True)
        if type(input_path) != str:
            input_path = ask_for_files(input_path, i, True)
        with open(input_path) as test_input:
            test = run_solution(cmd, test_input)
            
            # input
            test['stdin'] = test_input.read()
            
            # solution output
            corrected_line_separator = correct_line_separator(test['stdout'])
            test['stdout'] = corrected_line_separator['string']
            test['line_separator_consistency'] = corrected_line_separator['line_separator_consistency']
            
            # expected output
            output_path = generate_test_path(i, output_directory, False)
            if type(output_path) != str:
                output_path = ask_for_files(output_path, i, False)
            with open(output_path) as output_stream:
                test['expected_output'] = output_stream.read()
            test['expected_output'] = correct_line_separator(test['expected_output'])['string']
            
            # output evaluation
            test['is_correct_output'] = evaluate_output(test['stdout'], test['expected_output'])
            
            tests[i] = test
    
    return tests
