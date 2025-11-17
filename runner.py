import os
import subprocess

project_dir = os.path.dirname(__file__)
python_path = os.path.join(project_dir, ".venv/Scripts/python.exe")
allure_path = os.path.join(project_dir, "allure/bin/allure.bat")
gen_report_cmd = f"{allure_path} generate allure-results -o allure-report --clean"

# run_cmd = f"{python_path} -m pytest --html=reports/report.html -n 3 src/{project}/testcases_mweb/ --allure-label=suite:Web_Tests --alluredir=allure-results/"


def run_tests(project):
    try:
        # run_cmd = f"{python_path} -m pytest -n 3 src/{project}/testcases/test_prescreener.py -k test_data_from_json --alluredir=allure-results/"
        run_cmd = f"{python_path} -m pytest -k test_purchase_product -n 3 src/{project}/testcases/ --alluredir=allure-results/"
        subprocess.run(run_cmd, shell=True, check=True)
        print("Process executed successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {e}")


def generate_report():
    try:
        subprocess.run(gen_report_cmd, shell=True, check=True)
        print("Report generated successfully.")
    except subprocess.CalledProcessError as e:
        print(f"Error generating report: {e}")


def setup_jdk():
    os.environ["JAVA_HOME"] = "D:/Programs/Programming/jdk-17.0.12"
    os.environ["PATH"] = f"{os.environ['JAVA_HOME']}/bin:" + os.environ["PATH"]


run_tests("saucedemo")
# run_tests()
# run_tests()
setup_jdk()
generate_report()
# rename_report()
# merge_allure_reports(report_folder, report)
