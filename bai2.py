"""Bài 2: về xử lý ngoại lệ FileNotFoundError khi thực hiện chương trình đếm số từ trong file text
"""
filename = 'alice.txt'  
try:
    with open(filename, encoding='utf-8') as f_obj:  
        contents = f_obj.read()                      

except FileNotFoundError:                            
    msg = "File '" + filename + "' không tồn tại."
    print(msg)

else:                                                
    words = contents.split()                         
    num_words = len(words)                        
    print("File '" + filename + "' có " + str(num_words) + " từ.")