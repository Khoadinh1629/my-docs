# SQL – ngôn ngữ tuyệt vời để bạn thao tác với các cơ sở dữ liệu.
*Description:* Bạn đang tìm kiếm một hệ thống quản trị cơ sở dữ liệu cho mình? Bạn phân vân không biết ngôn ngữ nào dễ dàng nhất cho bạn để truy vấn hệ thống quản trị cơ sở dữ liệu mà mình đã chọn? SQL chính là câu trả lời cho cả hai câu hỏi trên của bạn đấy.

<div align="center">

  ![Picture 1](./Picture1.png) 

</div>

## SQL là gì?
SQL (viết tắt của cụm từ Structured Query Language - ngôn ngữ truy vấn có cấu trúc) là một ngôn ngữ tiêu chuẩn dùng để thực hiện thao tác lưu trữ và truy xuất dữ liệu lưu trữ trong một cơ sở dữ liệu quan hệ (relational database).

SQL được tiêu chuẩn hóa bởi ANSI (American National Standards Institute) – Viện tiêu chuẩn quốc gia Hoa Kỳ. Hiện nay, SQL được coi là ngôn ngữ phổ biến nhất trong các RDBMS (hệ quản trị cơ sở dữ liệu quan hệ) của các công ty lớn về công nghệ. Tất cả RDBMS như MySQL, Oracle, MS Access, Sybase, Informix, Postgres và SQL Server đều sử dụng SQL như là ngôn ngữ cơ sở dữ liệu chuẩn.

### Tại sao bạn nên đến với SQL?
Dưới đây là những lý do để bạn không thể bỏ qua SQL:
 - **Được sử dụng và hỗ trợ bởi nhiều công ty lớn:** hầu hết tất cả các ngôn ngữ lập trình cấp cao đều có hỗ trợ SQL, có thể kể ra như MS Visual Basic, MS Access, MS Visual Foxpro, DBase, DB2, Paradox, Oracle.

 - **Thao tác với dữ liệu cực kỳ dễ dàng:** Hầu hết những người đã dùng SQL đều khẳng định câu lệnh SQL đơn giản, dễ nhớ, dễ sử dụng và rất ngắn gọn, đem đến khả năng mắc lỗi ít hơn và tốc độ vận hành nhanh hơn so với nhiều ngôn ngữ khác. Không ngoa khi nói đây là 1 trong các ngôn ngữ dễ nhất.

 - **SQL giúp công việc lập trình dễ dàng hơn:** lưu nhiều dữ liệu cho nhiều ứng dụng khác nhau trên cũng một cơ sở dữ liệu và việc truy cập các cơ sở dữ liệu này trở lên đơn giản hơn nhờ một cách thức giống nhau. 

Đã hơn 50 năm kể từ khi SQL được hình thành năm 1970, ngôn ngữ này vẫn tồn tại và trụ vững đến ngày nay. Đây cũng 1 dẫn chứng hùng hồn cho thấy những vị thế của SQL rất khó bị dẫn mặt bởi bất kỳ một ngôn ngữ máy tính nào khác hiện tại.

### SQL làm việc như thế nào?
SQL làm việc với những dữ liệu có cấu trúc dạng bảng (table) như của Foxpro, DBase, Access. Một bảng dữ liệu bao gồm nhiều cột và hàng. Cột được gọi là trường và hàng là bản ghi của bảng. Cột cùng với tên gọi và kiểu dữ liệu xác định tạo nên cấu trúc của bảng. Khi bảng được tổ chức có hệ thống cho một mục đích, công việc nào đó, ta sẽ có một CSDL.

Khi các bảng được lưu thành CSDL thì ta có thể dùng SQL để phân tích, xử lý thông tin trong đó. Kết quả thực hiện của SQL thường sẽ là một bảng mới. Ngoài ra, SQL còn được dùng để cập nhật thông tin cho các CSDL đã có. Khi đó, kết quả câu lệnh SQL không phải là bảng mới mà chính là bảng đã được bổ sung cập nhật dữ liệu theo yêu cầu.

Thực hiện được điều đó là nhờ SQL có các công cụ là các Query (câu truy vấn). Mỗi Query là một câu lệnh SQL được xây dựng hoàn chỉnh và ghi lại để có thể mang ra sử dụng bất cứ lúc nào. Nếu sản phẩm của một Query là một bảng mới thì bảng này lại có thể được sử dụng trong các Query khác. Cứ như vậy ta có thể có một chuỗi các Query trước khi đi đến kết quả cuối cùng.

## SQL server là gì?
SQL Server là một RDBMS sử dụng câu lệnh SQL (Transact-SQL) để trao đổi dữ liệu giữa máy Client và máy cài SQL Server. 

### Một vài ấn bản SQL Server
**Enterprise:** chứa tất cả những đặc điểm nổi bật của SQL Server, bao gồm nhân bộ máy cơ sở dữ liệu, các dịch vụ đi kèm, các công cụ tạo và quản lý phân cụm SQL Server. Nó có thể quản lý các CSDL lớn tới 524 petabytes, đánh địa chỉ 12 terabytes bộ nhớ và hỗ trợ tới 640 bộ vi xử lý.

**Standard:** Rất thích hợp cho các công ty vừa và nhỏ vì giá thành rẻ hơn nhiều so với Enterprise Edition, nhưng lại bị giới hạn một số chức năng cao cấp khác, edition này có thể chạy tốt trên hệ thống lên đến 4 CPU và 2 GB RAM.

**Developer:** Có đầy đủ các tính năng của Enterprise Edition nhưng được chế tạo đặc biệt như giới hạn số lượng người kết nối vào Server cùng một lúc…

**Workgroup:** ấn bản SQL Server Workgroup bao gồm chức năng lõi cơ sở dữ liệu nhưng không có các dịch vụ đi kèm. Chú ý phiên bản này không còn tồn tại ở SQL Server 2012 trở về sau.

**Express:** tích hợp với Microsoft Visual Studio, nên dễ dàng để phát triển các ứng dụng dữ liệu đơn giản, an toàn trong lưu trữ và nhanh chóng trong triển khai. SQL Server Express là phiên bản miễn phí, nhưng nó chỉ dùng cho 1 bộ vi xử lý với 1GB bộ nhớ và 10GB file cơ sở dữ liệu.

### Công cụ làm việc với SQL Server
<div align="center">

  ![Picture 2](./Picture2.png) 

</div>  

Trang tải SQL Server.

Công cụ để làm việc với SQL Server cũng có tên là SQL Server được phát triển bởi Microsoft. Do bài viết có hạn, mình sẽ chỉ các bạn cách cài đặt và cấu hình trên window. Link hướng dẫn cài bằng các hệ điều hành khác hay pull từ Docker image, Big data analytic image bạn tìm ở đây. (Link)

Để tải phiên bản mới nhất, bạn bấm vào đường dẫn sau:

https://www.microsoft.com/en-us/sql-server/sql-server-2019#Install
Nhấp vào Window, một cửa sổ yêu cầu nhập thông tin cá nhân sẽ hiện ra, bạn cần nhập đầy đủ các trường này:

<div align="center">

  ![Picture 3](./Picture3.png) 

</div>

Sau khi nhập hết, bạn bấm Continue để bắt đầu tải.
Sau khi tải hoàn tất, bạn bấm vào tệp thực thi tên SQLServerVNext-SSEI-Eval.exe để lựa chọn cách thức bạn sẽ cài đặt vào máy tính của bạn. Ba lựa chọn đó là:

 - Basic: Cài đặt engine cho database theo cách tiêu chuẩn.

 - Custom: Cài đặt các thành phần tùy chọn cho engine của database. 

 - Download Media: tải bộ set up thôi (định dạng ISO\CAB ).

Mình thì sẽ chọn kiểu Custom vì nó gần gũi như cách cài đặt của những phần mềm khác.

<div align="center">

  ![Picture 4](./Picture4.png) 

</div>

Kế đến là chọn ổ đĩa và nơi để download các file cài đặt trong máy bạn, sau đó click vào install.

<div align="center">

  ![Picture 5](./Picture5.png) 

</div>

<div align="center">

  ![Picture 6](./Picture6.png) 

</div>

Ngồi chơi xơi nước cho đến khi các gói cài đặt được tải về xong, bạn sẽ thấy 1 trang SQL Server installer hiển thị như sau:

<div align="center">

  ![Picture 7](./Picture7.png) 

</div>

Nhấp vào Installation page, sau đó click New SQL Server stand-alone installation or add features to an existing installation.

Chọn án bản mà bạn muốn cài đặt. Tùy thuộc vào việc bạn muốn sử dụng phiên bản nào mà bạn sẽ lựa chọn giữa “Developer“, “Evaluation” và “Express“.

<div align="center">

  ![Picture 8](./Picture8.png) 

</div>

<div align="center">

  ![Picture 9](./Picture9.png) 

</div>

Đánh dấu mục I accept the license terms and Privacy Statement và bấm Next cho đến khi bạn thấy cửa sổ Instance Configuration.

<div align="center">

  ![Picture 10](./Picture10.png) 

</div>

Tại đây bạn sẽ đặt tên cho Instance của bạn. Sau đó bấm Next.

<div align="center">

  ![Picture 11](./Picture11.png) 

</div>

Tại cửa sổ Server Configuration, bạn chọn dịch vụ mà bạn muốn sử dụng và một số cài đặt khác như Password. Sau đó bấm Next.

<div align="center">

  ![Picture 12](./Picture12.png) 
  
</div>

Bước này yêu cầu bạn chọn các cơ chế xác thực bạn sẽ sử dụng, đặt mật khẩu cho tài khoản quản trị viên và chọn các tài khoản quản trị viên khác. Mình khuyên bạn sử dụng mixed-mode authentication cho phép người dùng có thể từ một miền hoặc được thêm thủ công trong SQL instace. Các tùy chỉnh khác bao gồm “Memory“, “TempDB“, “MaxDOP“, and “FILESTREAM“ cho phép bạn thiết lập theo ý bạn. Sau khi tùy chỉnh xong, bạn thêm người dùng quản trị rồi bấm Next.

Trong các cửa sổ tiếp theo, bạn chỉ việc nhấp “Next“ để chuyển sang cửa sổ summary, nơi những cài đặt của bạn đươc hiển thị để bạn check lại. Sau khi check xong, ấn “Install“.

Việc sau cùng là ngồi đợi thông báo hoàn tất cài đặt và ấn vào “Close“. SQL Server instance đã sẵn sàng để bạn sử dụng trên Window.

<div align="center">

  ![Picture 13](./Picture13.png) 

</div>

## Truy vấn cơ sở dữ liệu là gì?
Truy vấn cơ sở dữ liệu là cách tìm kiếm và biên dịch dữ liệu từ một hoặc nhiều bảng. Trong sql là thao tác trích xuất thông tin được lưu trữ trong các bảng hay CSDL. Thông tin được truy xuất thông qua các cột và thông tin cần trích xuất có thể thuộc một hoặc nhiều bảng.

### Nhóm truy vấn dữ liệu (DQL)
Gồm các lệnh truy vấn lựa chọn (Select) để lấy thông tin nhưng không làm thay đổi dữ liệu trong các CSDL.
Cú pháp câu lệnh `SELECT`:
```sql
SELECT expressions
FROM table_name
WHERE condition1, condition2,…., conditionN;

```
Khi truy vấn trên nhiều bảng, phải kết nối các bảng Có hai kiểu kết nối:

 - *Kết nối trong:* mệnh đề WHERE chỉ ra các trường khóa của các bảng cần kết nối phải như nhau hoặc dùng từ khóa JOIN trong mệnh đề FROM.

 - *Kết nối ngoài:* sử dụng từ khóa `LEFT/RIGHT` `OUTER` `JOIN` trong mệnh đề `FROM`.

Ví dụ:
```sql
SELECT student_name
FROM student
WHERE age < 18;
```
### Nhóm định nghĩa dữ liệu (DDL)
Gồm các lệnh tạo, xóa hay thay đổi các bảng dữ liệu như: `CREATE`, `DROP`, `ALTER`...

**`CREATE TABLE`**: tạo một bảng mới trong CSDL.
```sql
CREATE TABLE table_name (column_name1 data_type(size), column_name2 data_type(size),…., column_nameN data_type(size));
```
Trong đó:
 - table_name là tên bảng cần tạo,
 - column_name là tên các trường cần tạo,
 - data_type là kiểu dữ liệu tương ứng.
 - option là một số ràng buộc như giá trị mặc định, not null,…


Ví dụ:
```sql
CREATE TABLE Employee(Name varchar2(20), D.O.B. date, Salary number(6);
```
`ALTER TABLE`: thay đổi cấu trúc của một bảng trong CSDL như: Thêm/xóa cột trong bảng; Thay đổi kiểu dữ liệu cho các cột trong bảng; Thay đổi thuộc tính bộ nhớ cấp cho bảng...

Thêm cột:
```sql
ALTER TABLE table_name ADD (column_name1 data_type (size), column_name2 data_type (size),….., column_nameN data_type (size));
```

Ví dụ:
```sql
ALTER TABLE Student ADD (Address varchar2(20));
ALTER TABLE Student ADD (Age number(2), Marks number(3));
```
	
Xóa cột:
```sql
ALTER TABLE table_name DROP COLUMN column_name;
```
Ví dụ:
```sql
ALTER TABLE Student ADD (Address varchar2(20));
ALTER TABLE Student ADD (Age number(2), Marks number(3));
```

### Nhóm thao tác dữ liệu (DML)
Gồm các lệnh làm thay đổi dữ liệu lưu trong các bảng: Insert, Delete, Update...

**`INSERT`**: Thêm dòng mới.

Cú pháp:
```sql
INSERT INTO table_name (column_name1, column_name2,….,column_nameN) VALUES (value1, value2,….,valueN);
```
Hoặc:
```sql
INSERT INTO table_name VALUES (value1, value2,….,valueN);
```

Ví dụ:
<div align="center">

  ![Picture 14](./Picture14.png)

  </div>

**`UPDATE`**: cập nhật/sửa đổi dữ liệu trong bảng

Cú pháp: 
- Update toàn bộ hàng:
```sql
UPDATE table_name SET column_name1 = value1, column_name2 = value2,….,column_nameN = valueN 
```
 - Update hàng được chỉ định cụ thể:
 ```sql
UPDATE table_name SET column_name1 = value1, column_name2 = value2,….,column_nameN = valueN    [WHERE CONDITION]
```
Ví dụ:

<div align="center">

  ![Picture 15](./Picture15.png) 

</div>

**`DELETE`**: xóa dữ liệu trong bảng.
Cú pháp:
```sql
DELETE FROM TableName [WHERE condition];	
```

Có thể xóa toàn bộ nội dung bảng với cú pháp:
```sql
DELETE FROM TableName ;	
```

Ví dụ:
```sql
DELETE FROM EMPLOYEES WHERE EMPLOYEE_ID = 921;	DELETE FROM EMPLOYEES	
```
### Nhóm điều khiển dữ liệu (DCL)
Gồm các lệnh quản lý quyền truy nhập vào dữ liệu và các bảng (`Grant`, `Revoke`, …)

**`GRANT`**: Cung cấp các quyền (như tạo View – Create View, cập nhật - Update, xóa - Delete…) cho người sử dụng trên CSDL hoặc trên các bảng. Cú pháp:
- CSDL:
```sql
GRANT privilege1, privilege2, … TO database;	
```
- Bảng:
```sql
GRANT privilege1, privilege2,… ON database.TableName TO UserName;
```	
Ví dụ cấp quyền tạo View cho người dùng CSDL HR:
```sql
GRANT CREATE VIEW TO HR;	
```
Ví dụ cấp các quyền lựa chọn, thêm, cập nhật dữ liệu
trên bảng EMPLOYEES cho admin của CSDL HR:
```sql
GRANT SELECT, INSERT, UPDATE
ON HR.EMPLOYEES TO HR_ADMIN;
```

**`REVOKE`**: Thu hồi các quyền đã cấp cho người sử dụng trên CSDL hoặc trên các bảng.
```sql
REVOKE object_privileges ON table_name FROM user1, user2,… userN;
```
Ví dụ:

- Thu hồi quyền tạo View cho người dùng *CSDL HR*:
```sql
REVOKE CREATE VIEW TO HR;	
```
Thu hồi các quyền lựa chọn, thêm, cập nhật dữ liệu trên bảng *EMPLOYEES* cho admin của *CSDL HR*:
```sql
REVOKE SELECT, INSERT, UPDATE ON HR.EMPLOYEES TO HR_ADMIN;	
```

### Tài liệu để học tập SQL
Như đã nói, SQL là ngôn ngữ đơn giản nhất và phổ biến nhất để truy cập hệ quản trị cơ sở dữ liệu. Bạn có thể tìm thấy tài liệu hướng dẫn tự học, các guild, manual miễn phí từ nhiều nguồn khác nhau trên internet bằng Google. Một số tài liệu hữu ích chia sẻ đến bạn như sau:

Giáo trình: [Ebook Giáo trình SQL](https://cuongquach.com/ebook-giao-trinh-sql-tran-nguyen-phong-pdf.html) – Trần Nguyên Phong.

Forum: https://vietjack.com/sql/;

Sách: [SQL Tutorial - SQL structured query language](https://drive.google.com/file/d/0B1e2ltp8qw9Yb0ZhOEFjcTF1ZVU/view?usp=sharing), [Mastering SQL Server](https://drive.google.com/file/d/0B1e2ltp8qw9YclVFWjBBc2N2ZFk/view?usp=sharing).

Website: http://www.tutorialspoint.com/sql/, http://www.mysqltutorial.org/.

## Kết luận
Bài viết vừa rồi giới thiệu các bạn các khái niệm căn bản về ngôn ngữ SQL, cách cài đặt SQL Server 2019 và một số câu lệnh phổ biến của ngôn ngữ này. Hy vọng các bạn sẽ tìm thấy những điều hữu ích cho công việc của các bạn.


Tham khảo:

https://hackr.io/blog/sql-commands.

https://viblo.asia/p/thaovtp-tim-hieu-ve-sql-va-mot-so-cau-lenh-sql-co-ban-jamoG8q1vz8P.

https://o7planning.org/vi/10239/huong-dan-hoc-sql-cho-nguoi-moi-bat-dau-voi-sql-server.

https://quantrimang.com/sql-cong-cu-quan-ly-csdl-dien-hinh-727.
