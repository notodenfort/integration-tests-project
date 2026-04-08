from app.files import save_report, read_report

def test_write_and_read_file(tmp_path):
    file_path = tmp_path / "report.txt"
    test_text = "Hello, this is a test report!"
    save_report(str(file_path), test_text)
    read_text = read_report(str(file_path))
    assert read_text == test_text