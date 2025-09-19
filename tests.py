from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file
def main():
    working_dir = "Calculator"
    root_contents = get_files_info(working_dir)
    print(root_contents)
    pkg_contents = get_files_info(working_dir,'pkg')
    print(pkg_contents)

    invalid_test1 = get_files_info(working_dir,'/bin')
    print(invalid_test1)
    invalid_test2 = get_files_info(working_dir,'../')
    print(invalid_test2)

    file_content=get_file_content(working_dir,"lorem.txt")
    print(file_content)

    main_content = get_file_content(working_dir,"main.py")
    print(main_content)

    inside_dir = get_file_content(working_dir,"pkg/calculator.py")
    print(inside_dir)

    outside_dir = get_file_content(working_dir,"/bin/cat")
    print(outside_dir)

    overwrite = write_file(working_dir,"lorem.txt","this is not lorem ipsum")
    print(overwrite)

    createnew = write_file(working_dir,"pkg/morelorem.txt","created new lorem ipsum")
    print(createnew)

    run_python = run_python_file(working_dir,"main.py",["3 + 5"])
    print(run_python)
main()