employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"

employee["base_salary"] = 15000000

del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)

# Lỗi 1: 
#  employee_id = employee[0]
#  Nguyên nhân: Dòng này gây ra lỗi KeyError: 0. Dictionary trong Python quản lý các phần tử dưới dạng: 
#  cặp key: value chứ không sắp xếp theo thứ tự chỉ mục số nguyên (index) tăng dần từ 0 như kiểu dữ liệu List hay Tuple.
#  Do đó, Python hiểu số 0 ở đây là một key và cố gắng tìm key này trong từ điển nhưng không thấy.

# Lỗi 2: 
# full_name = employee["name"]
# Nguyên nhân: Gây lỗi KeyError: 'name' vì trong dictionary employee ban đầu không định nghĩa key nào tên là "name".
# Key đúng để lấy họ tên nhân viên là gì? Key đúng được khai báo ở trên là "full_name".

