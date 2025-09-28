import inspect
import colorama
from datetime import datetime
import os

colorama.init(True)


def error_decrator(msg=''):
    def actual_decorator(func):

        def wrapper(*args, **kwargs):

            try:

                return func(*args, **kwargs)
            except Exception as e:

                caller_frame = inspect.stack()[1]


                now = datetime.now()

                print(
                    colorama.Fore.RED + '|ERROR|',
                    f'[h:{now.hour:02} m:{now.minute:02} s:{now.second:02}], '
                    f'|{os.getcwd()}| |{e.__class__.__name__}: {e}| '
                    f'line: {caller_frame.lineno} | {msg}' + colorama.Style.RESET_ALL
                )

        return wrapper

    return actual_decorator


def warning_handler(msg=''):
    caller_frame = inspect.stack()[1]
    now = datetime.now()
    print(
        colorama.Fore.YELLOW + '|WARNING|',
        f'[h:{now.hour:02} m:{now.minute:02} s:{now.second:02}], '
        f'|{os.getcwd()}| line: {caller_frame.lineno} | {msg}' + colorama.Style.RESET_ALL
    )


def info_handler(msg=''):
    caller_frame = inspect.stack()[1]
    now = datetime.now()
    print(
        colorama.Fore.GREEN + '|INFO|',
        f'[h:{now.hour:02} m:{now.minute:02} s:{now.second:02}], '
        f'|{os.getcwd()}| line: {caller_frame.lineno} | {msg}' + colorama.Style.RESET_ALL
    )



