# Sử dụng image Maven/JDK 11
FROM  maven:3.6.0-jdk-11-slim

# Đặt thư mục làm việc
WORKDIR /home

# 1. SAO CHÉP pom.xml
# Sao chép file build chính vào trước
COPY src/pom.xml .

# 2. TẢI DEPENDENCIES
# Chạy lệnh này để tải các thư viện. Docker sẽ cache layer này.
# Lần build sau sẽ nhanh hơn nhiều nếu file pom.xml không đổi.
RUN mvn dependency:go-offline -B

# 3. SAO CHÉP MÃ NGUỒN (ĐÂY LÀ PHẦN SỬA CHÍNH)
# Lệnh này sao chép NỘI DUNG của thư mục 'src' bên ngoài
# (tức là thư mục 'src' bên trong cùng với 'main') vào /home.
# Kết quả là ta có /home/src/main/java... là cấu trúc chuẩn Maven.
COPY src/ .

# 4. BUILD DỰ ÁN
# Build ứng dụng, Maven sẽ tìm thấy /home/pom.xml và /home/src/main/java
RUN mvn clean package

# 5. LỆNH CHẠY
# Giữ nguyên lệnh chạy với cổng debug 5051
CMD ["java", "-jar", "-agentlib:jdwp=transport=dt_socket,server=y,suspend=n,address=*:5051", "target/server.jar"]