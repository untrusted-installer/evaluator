from engine import *

def format_path(path: str) -> str:
    single_quote = "'"
    double_quote = '"'
    if path[0] == single_quote and path[-1] == single_quote:
        path = path[1:len(path) - 1]
    elif path[0] == double_quote and path[-1] == double_quote:
        path = path[1:len(path) - 1]
    return path

print('Welcome to Evaluator!')
print('You can evaluate your solution to the competitive programming task.')
print('Currently, we only support Python 3.7.3')
print('You need to provide inputs and outputs.')
print('All the inputs and outputs must be separated in files and each input/output name must contain test number and')
print('in/input or out/output keyword respectively.')
print('All the inputs and outputs can be in the same directory, but they also can be separated.')
print('In the directory/directories must not be anything besides inputs/outputs.')
print('Currently, we do not support zip files.')

solution_path = format_path(input('Enter the solution path: '))
input_path = format_path(input('Enter the path to the directory where all the inputs are located: '))
output_path = format_path(input('Enter the path to the directory where all the outputs are located: '))

evaluation_results = evaluate_solution(solution_path, 'python', input_path, output_path)

for i in range(1, len(evaluation_results) + 1):
    print(f'Test #{i}:')
    print()
    
    # return code
    print(f'Return code: {evaluation_results[i]["return_code"]}')
    if evaluation_results[i]['return_code'] == 0:
        print('Status: OK')
    else:
        print('Status: Wrong!')
    print()
    
    # stderr
    print(f'Errors:\n{evaluation_results[i]["stderr"]}', end='')
    if evaluation_results[i]['stderr'] == '':
        print('Status: OK')
    else:
        if evaluation_results[i]['stderr'][-1] == '\n':
            print()
        print()
        print('Status: Wrong!')
    print()
    
    # stdout
    print(f'Solution output:\n{evaluation_results[i]["stdout"]}')
    if evaluation_results[i]['stdout'][-1] != '\n':
        print()
    print(f'Expected output:\n{evaluation_results[i]["expected_output"]}')
    if evaluation_results[i]["expected_output"][-1] != '\n':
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
