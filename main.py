import os
import shutil
class Pythonexe:      #tables_creator
    def __init__(self):
        global exe
        exe = input('Enter your python file name :')
        st= input('Do have used any non builtin library/module "yes" or "no": ')
        x=''
        if(st=='yes'):
            mod=input('enter your module name : ')
            x='--collect-all'+mod
        else:
            pass
        os.system(f'cmd /k "cd C:\Program Files\Applications & pyinstaller {exe}.py --onefile {x}& exit "')

    def file_handle(self):
        temp=f'C:\Program Files\Applications\dist\{exe}.exe'

        prmnt='C:\Program Files\Applications\exe-apps'
 
        temp1 = 'C:/Program Files/Applications/dist'

        temp2 = 'C:/Program Files/Applications/build'

        shutil.copy(temp, prmnt)

        shutil.rmtree(temp1)
        shutil.rmtree(temp2)





#pyinstaller --hidden-import=google.generativeai main.py --onefile --noconsole
maker = Pythonexe()
maker.file_handle()


