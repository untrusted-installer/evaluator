import os
import subprocess

translators = {
    'g++': {
        'path': './translators/winlibs-x86_64-posix-seh-gcc-8.5.0-mingw-w64-9.0.0-r1/mingw64/bin/g++.exe',
        'needs_compiling': True,
        'is_interpreter': False
    },
    'python': {
        'path': './translators/python-3.7.3-embed-amd64/python.exe',
        'needs_compiling': False,
        'is_interpreter': True
    }
}

def correct_line_separator(text: str):
    """
    Modifies line separators in the string to LF.

    Parameters:
        text: str, text which line endings will be corrected, changed to LF
    """
    line_separators = []
    if '\r\n' in text:
        line_separators.append('\r\n')
        text = text.replace('\r\n', '\n')
    elif '\n\r' in text:
        line_separators.append('\n\r')
        text = text.replace('\n\r', '\n')
    output = {
        'formatted_text': text,
        'line_separator_consistency': len(line_separators) != 2
    }
    return output

# asks user to choose which file is the appropriate for the test
def ask_for_files(files: list[str], test_number: int, is_input: bool) -> str:
    if files:
        if is_input:
            print(
                f'Select the file which has the correct input for test #{test_number}:')
        else:
            print(
                f'Select the file which has the correct output for test #{test_number}:')
        
        # print all the files
        for i, file_path in enumerate(files):
            print(f'{i + 1}. {file_path}')
        file_number = int(input('Enter the file number: '))
        print()
        
        return files[file_number - 1]
    else:
        if is_input:
            print(f'We did not find any input for test #{test_number}.')
        else:
            print(f'We did not find any output for test #{test_number}.')
        file: str = input('Enter the file path: ')
        return file

# checks if solution output is identical to expected output
def evaluate_output(solution_output: str, expected_output: str) -> bool:
    return solution_output == expected_output

# runs solution with test input and catches output, errors and return code
def run_solution(cmd: list[str], input_stream):
    running_data = subprocess.Popen(cmd, stdin=input_stream,
                                       stdout=subprocess.PIPE,
                                       stderr=subprocess.PIPE)
    running_data.wait()
    output, errors = running_data.communicate()
    return_code = running_data.returncode
    return {
        'output': output.decode('UTF-8'),
        'errors': errors.decode('UTF-8'),
        'return_code': return_code
    }

def get_translator_path(translator_name: str) -> str:
    translator_path: str = translators[translator_name['path']]
    return translator_path

def get_executable_name(path: str) -> str:
    path = path[path.rindex('/') + 1:]
    path = path[:path.rindex('.')]
    if os.name == 'nt':
        path += '.exe'
    path = './compiling_cache/' + path
    return path

def generate_solution_run_cmd(translator: str, solution_path: str) -> dict:
    if translators[translator]['needs_compiling']:
        if not os.path.exists('./compiling_cache'):
            os.mkdir('./compiling_cache')
        compilation_data = subprocess.Popen(
            [translators['g++']['path'],
             solution_path,
             '-o',
             get_executable_name(solution_path),
             '-static',
             '-std=c++17',
             '-O2',
             '-Wall'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE)
        compilation_data.wait()
        output, errors = compilation_data.communicate()
        output = output.decode('UTF-8')
        errors = errors.decode('UTF-8')
        return_code = compilation_data.returncode
        if errors != '' or return_code != 0:
            return {'is_compiled': True,
                    'compilation_data': {
                        'is_compiled': True,
                        'compilation_error': True,
                        'compiled_file': None,
                        'output': output,
                        'errors': errors,
                        'return_code': return_code
                    }
                    }
        return {'cmd': [get_executable_name(solution_path)],
                'compilation_data': {
                    'is_compiled': True,
                    'compilation_error': False,
                    'compiled_file': get_executable_name(solution_path),
                    'output': output,
                    'errors': errors,
                    'return_code': return_code
                }
                }
    return {
        'cmd': [get_translator_path(translator), solution_path],
        'compilation_data': {
            'is_compiled': False
        }
    }

# finds appropriate file/files for the test
def generate_test_path(test_number, test_directory, is_input: bool,
                       used_files: list[str]):
    matches: list[str] = []
    for i in os.listdir(test_directory):
        if os.path.join(test_directory, i) not in used_files:
            if str(test_number) in i:
                
                if is_input:
                    if 'in' in i.lower():
                        matches.append(os.path.join(test_directory, i))
                
                else:
                    if 'out' in i.lower():
                        matches.append(os.path.join(test_directory, i))
    
    if len(matches) != 1:
        matches = [ask_for_files(matches, test_number, is_input)]
    return matches[0]

# coordinates the evaluation and runs the whole pipeline
def evaluate_solution(solution_path: str, translator: str, input_directory: str,
                      output_directory: str):
    # if input and output are in the same directory that must mean that for each
    # input there is exactly one output so we divide by 2 to find how many test
    # cases exists
    if input_directory == output_directory:
        number_of_tests = int(len(os.listdir(input_directory)) / 2)
    else:
        number_of_tests = len(os.listdir(input_directory))
    translation_data = generate_solution_run_cmd(translator, solution_path)
    tests = {
        'compilation_data': translation_data['compilation_data']
    }
    if tests['compilation_data']['is_compiled']:
        if tests['compilation_data']['compilation_error']:
            return tests
    cmd: list[str] = translation_data['cmd']
    used_files = []
    for i in range(number_of_tests, 0, -1):
        input_path = generate_test_path(i, input_directory, True, used_files)
        used_files.append(input_path)
        
        with open(input_path) as test_input:
            test = run_solution(cmd, test_input)
            
            # input
            test_input.seek(0)
            test['input'] = test_input.read()
            
            # solution output
            corrected_line_separator = correct_line_separator(test['output'])
            test['output'] = corrected_line_separator['formatted_text']
            test['line_separator_consistency'] = corrected_line_separator['line_separator_consistency']
            
            # expected output
            output_path = generate_test_path(i, output_directory, False,
                                             used_files)
            used_files.append(output_path)
            with open(output_path) as output_stream:
                test['expected_output'] = output_stream.read()
            test['expected_output'] = correct_line_separator(test['expected_output'])['formatted_text']
            
            # output evaluation
            test['is_correct_output'] = evaluate_output(test['output'],
                                                        test['expected_output'])
            
            # adding current test to other tests
            tests[i] = test
    
    # delete compiling cache
    os.remove(get_executable_name(solution_path))
    return tests
