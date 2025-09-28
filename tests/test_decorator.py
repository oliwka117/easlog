"""import module"""
import easlog

"""Creating a test function and using a decorator"""
@easlog.error_decrator(msg='test msg')
def error_func_1():

    """NameError"""
    print(helloWorld)

"""run function"""
error_func_1()

"""output: |ERROR| [h:11 m:22 s:33], |<current path>| |NameError: name 'helloWorld' is not defined| line: 12 | test msg"""