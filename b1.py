import bcrypt

def hash_password(password: str) -> str:
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode("utf-8")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    password_bytes = plain_password.encode("utf-8")
    hashed_bytes = hashed_password.encode("utf-8")
    return bcrypt.checkpw(password_bytes, hashed_bytes)

password = "Rikkei@123"

hashed_password = hash_password(password)

print(hashed_password)
print(verify_password("Rikkei@123", hashed_password))
print(verify_password("Rikkei@456", hashed_password))

# Vì sao không nên lưu mật khẩu trực tiếp vào database?
# Vì nếu database bị lộ, kẻ tấn công có thể nhìn thấy toàn bộ mật khẩu của người dùng
# Nếu lưu hash, dữ liệu bị lộ vẫn không trực tiếp chứa mật khẩu gốc

# Vì sao cùng một mật khẩu nhưng hai lần băm có thể tạo ra hai chuỗi hash khác nhau?
# Vì mỗi lần bcrypt.gensalt() tạo một Salt ngẫu nhiên khác nhau


# Salt có tác dụng gì trong việc chống Rainbow Table?
# Salt làm cho mỗi mật khẩu được băm thành một giá trị khác nhau,
# khiến các bảng Rainbow Table được tạo sẵn khó sử dụng để tìm mật khẩu
# ngay cả khi hai người dùng có cùng mật khẩu, hash của họ vẫn có thể khác nhau
# do Salt khác nhau