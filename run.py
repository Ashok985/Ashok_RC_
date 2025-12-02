import pytest
#import pdfkit
import os
#
 
def run_tests():
 
    html_report = r'C:/Users/HP/OneDrive/Desktop/Automation PW/report.html'
 
    os.makedirs(os.path.dirname(html_report), exist_ok=True)#returns the folder part of thefile path
 
 
    # Run pytest with HTML report generation
    pytest.main([
        'tests',                     # directory containing tests
        f'--html={html_report}',    # generate HTML report
        '--self-contained-html',   # ensures full standalone HTML
        '--capture=tee-sys'        #print all statatemt in the console and report html  
    ])
   
 
if __name__ == "__main__":
    run_tests()