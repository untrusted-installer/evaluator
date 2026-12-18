from engine import *
import os

def format_path(path: str) -> str:
    single_quote = "'"
    double_quote = '"'
    if path[0] == single_quote and path[-1] == single_quote:
        path = path[1:len(path) - 1]
    elif path[0] == double_quote and path[-1] == double_quote:
        path = path[1:len(path) - 1]
    if os.name == 'nt':
        path = path.replace('\\', '/')
    return path

print('Welcome to Evaluator!')
print('You can evaluate your solution to the competitive programming problem.')
print('Please read README.md if you have not already.')
print()

solution_path: str = format_path(input('Enter the solution path: '))
input_path: str = format_path(input('Enter the path to the directory where all the inputs are located: '))
output_path: str = format_path(input('Enter the path to the directory where all the outputs are located: '))

print('Select translator:')
print('1. CPython 3.7.3')
print('2. G++')
selection = int(input('Enter the translator number: ')) - 1
translators = ['python', 'g++']
translator = translators[selection]

evaluation_results = evaluate_solution(solution_path, translator, input_path,
                                       output_path)

compilation_error: bool = False
if evaluation_results['compilation_data']['is_compiled']:
    print('Compilation:')
    print()
    if evaluation_results['compilation_data']['compiled_file'] is None:
        print('Compilation error!')
        compilation_error = True
    else:
        #print(evaluation_results['compilation_data']['compiled_file'])
        pass
    print(f'Output: {evaluation_results["compilation_data"]["output"]}')
    print(f'Errors: {evaluation_results["compilation_data"]["errors"]}')
    print(f'Return code: {evaluation_results["compilation_data"]["return_code"]}')
    print()

if not compilation_error:
    # one of the elements is reserved for compilation data so we do not add one
    # to the upper bound
    for i in range(1, len(evaluation_results)):
        print(f'Test #{i}:')
        print()
        
        # return code
        print(f'Return code: {evaluation_results[i]["return_code"]}')
        if evaluation_results[i]['return_code'] == 0:
            print('Status: OK')
        else:
            print('Status: Wrong!')
        print()
        
        # errors
        print(f'Errors:\n{evaluation_results[i]["errors"]}', end='')
        if evaluation_results[i]['errors'] == '':
            print('Status: OK')
        else:
            if evaluation_results[i]['errors'][-1] == '\n':
                print()
            print()
            print('Status: Wrong!')
        print()
        
        # input
        print(f'Input:\n{evaluation_results[i]["input"]}')
        if evaluation_results[i]['input'][-1] != '\n':
            print()
        
        # output
        print(f'Solution output:\n{evaluation_results[i]["output"]}')
        if evaluation_results[i]['output'][-1] != '\n':
            print()
        print(f'Expected output:\n{evaluation_results[i]["expected_output"]}')
        if evaluation_results[i]['expected_output'][-1] != '\n':
            print()
        if evaluation_results[i]['is_correct_output']:
            print('Status: OK')
        else:
            print('Status: Wrong!')
        print()
        
        # line separator consistency
        if not evaluation_results[i]['line_separator_consistency']:
            print('WARNING: line separators are not consistent!')
            print()

os.system('pause')
