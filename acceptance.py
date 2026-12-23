#!/usr/bin/env python3.6

from config import SENSITIVE_DATA_PATH
from config import OTHER_DATA_PATH
import time
from ccBcc import cc_bcc
from login import login_get_report
from filterOutput import acceptance_test
from in_one_session import in_one_session
import subprocess
import sys
from languages_test import langs
from bdat_one_session import several_messages_one_session
from login import read_csv_to_list
sys.path.append(fr'{OTHER_DATA_PATH}\filesSendingTest')
from filesSendingTest.filesSendingSBDisabled2 import send_sbd
from filesSendingTest.filesSendingSBEnabled2 import send_ebd

address = SENSITIVE_DATA_PATH
creds = read_csv_to_list(address)
cred_rec = [creds[16], creds[17]]
cred_rec2 = [creds[21], creds[22]]
# Provide the path to your PowerShell script
script_path1 = fr'{OTHER_DATA_PATH}\dbcommand.ps1'
script_path2 = fr'{OTHER_DATA_PATH}\acceptance_sending_messages.ps1'
script_path3 = fr'{OTHER_DATA_PATH}\digesttrigger.ps1'
script_path4 = fr'{OTHER_DATA_PATH}\dbcommand2.ps1'

def run_powershell_script(script_path):
    try:
        # Use the 'powershell' command to open a PowerShell window and run the script
        subprocess.run(['powershell', '-ExecutionPolicy', 'Bypass', '-File', script_path], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")


def main_test():
    print('Sending the main pack of test messages.\n')
    cc_bcc()
    run_powershell_script(script_path2)
    print('===== Main messages\' pack was sent. =====')
    print('\n===== Waiting a few min until UI/DB updated with new logs: =====')
    for i in range(2):
        remaining_time = 2 - i
        print(f"{remaining_time} minute(s) remaining...")
        time.sleep(60)  # 60 seconds = 1 minute
    print('\n\n===== Getting the main cases result =====\n\n')
    try:
        get_email_report = login_get_report()  # login and getting report
        acceptance_test(get_email_report)  # filter report data and write results in file
    except (ConnectionError, TimeoutError) as e:
        print(f"Execution error: {e}")
    run_powershell_script(script_path3)
    run_powershell_script(script_path4)
    print('\n===== Main test completed =====\n')


def single_session_sending():
    print('===== Checking several messages in one smtp session. =====')
    print('DATA')
    in_one_session()
    # print('\nBDAT inbound\n')
    # several_messages_one_session(creds[23],creds[14],25,creds[22],cred_rec)
    # print('\nBDAT outbound\n')
    # several_messages_one_session(creds[24], creds[16], 25, creds[16], cred_rec2)
    print("In one session messages sent")


def languages_test():
    print('\n===== Languages check: =====\n')
    langs()
    print("Language test messages sent")


def sb_file_tests():
    print('===== Sending files with Sandbox disabled: =====\n')
    send_sbd()  # send a list of files with sandbox disabled
    print('Wait 2 minutes to finish processing files with sandbox disabled')
    time.sleep(120)  # Wait 2 minutes to finish processing files with sandbox disabled
    print('enabling sandbox and sending messages')
    script_path3 = fr'{OTHER_DATA_PATH}\enable_sandbox.ps1'
    run_powershell_script(script_path3)  # enable sandbox
    print('\n')
    send_ebd()  # send a list of files with sandbox enabled
    print("Sandbox test messages sent")


def menu_call():
    while True:
        res = input("Select full test or part of test to run:\n1 - full test\n2 - main tests\n3-5 are main + the chosen test\n3 - in one session\n4 - different languages\n5 - file test with sandbox\n6 - exit\n\n").strip()
        try:
            result = int(res)
            if 1 <= result <= 6:
                break
            print("Number must be between 1 and 6 (inclusive). Please try again.")
            break
        except ValueError:
            print(f"{res} is not integer, try input again")

    return result


def main():
    menu_choice = menu_call()
    if menu_choice == 6:
        print("Exit option chosen")
        return
    print('===== Updating customers DB rules and brand. =====\n')
    run_powershell_script(script_path1)
    while True:
        if menu_choice == 1:
            print("Full test running")
            main_test()
            single_session_sending()
            languages_test()
            sb_file_tests()
            break
        elif menu_choice == 2:
            print("Main test running")
            main_test()
            break
        elif menu_choice == 3:
            print("Main + 'in one session' test running")
            main_test()
            single_session_sending()
            break
        elif menu_choice == 4:
            print("Main + 'language' test running")
            main_test()
            languages_test()
            break
        else:
            print("Main + 'Sandbox' test running")
            main_test()
            sb_file_tests()
            break

    print('Test is Finished')


if __name__ == '__main__':
    main()
