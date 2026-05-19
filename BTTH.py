while True:
    count = int(input("Nhập số lượng nhân viên: "))
    for i in range (1,count+1):
        print(f'Nhập thông tin nhân viên thứ {i}')
    name = input("Nhập tên nhân viên: ")
    work_day = int(input("Nhập số ngày đi làm: "))
    if work_day > 20 :
        print("nhân viên chuyên cần tốt")
    else:
        print("cần cải thiện chuyên cần")
    print(f'thông tin nhân viên thứ {i}: tên: {name}, ngày làm việc: {work_day}')
    choice = input("bạn muốn thoát hay ở lại(y/n): ")
    if choice != "y":
        print("thoát chương trình!")
        break
    