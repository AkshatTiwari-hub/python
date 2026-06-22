import shutil
import os
shutil.copy("intro.txt",'report1.txt')
os.rename("report1.txt","copy_intro.txt")
#os.remove("heel.txt")