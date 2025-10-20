"""Bài 4. Tệp nén là một loại lưu trữ chứa một hoặc nhiều tệp đã bị giảm kích thước. 
Nén tập tin trong các hệ điều hành hiện đại thường khá đơn giản.
Viết chương trình nén và giải nén tệp bằng Python
"""
import zipfile
import os

def nen_tap_tin(ten_zip, danh_sach_tap_tin):
    with zipfile.ZipFile(ten_zip, 'w') as zipf:
        for tap_tin in danh_sach_tap_tin:
            if os.path.exists(tap_tin):  
                zipf.write(tap_tin)
                print(f" Đã nén: {tap_tin}")
            else:
                print(f" File '{tap_tin}' không tồn tại, bỏ qua.")
    print(f"\n Tất cả tệp đã được nén vào '{ten_zip}' thành công!")

files = ['f1.txt', 'f2.txt', 'f3.txt']  
ten_file_zip = 'du_lieu.zip'

nen_tap_tin(ten_file_zip, files)