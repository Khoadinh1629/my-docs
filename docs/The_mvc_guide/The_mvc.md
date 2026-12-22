# MVC – mô hình của giới lập trình web chuyên nghiệp
*Description:* Khi đã có dự tính trở thành một lập trình viên Web, bạn không thể nào không biết đến mô hình MVC. Các dự án website của các chuyên gia thường áp dụng mô hình này trong quá trình xây dựng và phát triển web. Vậy mô hình này là gì? Tầm ảnh hưởng của nó – công việc làm web như thế nào? Hãy cùng tìm hiểu trong bài viết này.

## MVC là gì?
MVC là từ viết tắt của 'Model View Controller'. Nó là 1 mô hình phân bố source code thành 3 phần khác nhau: Model, View và Controller, mỗi thành phần có một nhiệm vụ riêng biệt và độc lập với các thành phần khác.

### Cấu trúc và chức năng của các thành phần trong mô hình MVC.
<div align="center">

  ![Picture 1](./Picture1.png) 
  
  *Mô hình MVC.*

</div>

 - **Model** : là nơi chứa những nghiệp vụ tương tác với dữ liệu hoặc hệ quản trị cơ sở dữ liệu (mysql, mssql… ); nó sẽ bao gồm các class/function xử lý nhiều nghiệp vụ như kết nối database, truy vấn dữ liệu, thêm – xóa – sửa dữ liệu…

 - **View** : là nơi chứa những đối tượng của giao diện GUI như: một nút bấm, khung nhập, menu, hình ảnh… nó đảm nhiệm nhiệm vụ hiển thị dữ liệu và tương tác với người dùng. Có thể hiểu nó như tập hợp của các form hay các file HTML

 - **Controller** : Có nhiệm vụ nhận, điều hướng các yêu cầu từ người dùng và gọi các phương thức xử lý chúng. Nó sẽ gồm những class/ function xử lý nhiều nghiệp vụ logic giúp lấy đúng dữ liệu thông tin cần thiết nhờ các nghiệp vụ lớp Model cung cấp và hiển thị dữ liệu đó ra cho người dùng nhờ lớp View.

### Cách hoạt động của mô hình MVC
<div align="center">

  ![Picture 2](./Picture2.png) 

</div>

Trình tự luồng sự kiện được xử lý trong MVC:

 - Đầu tiên, xuất hiện một yêu cầu từ phía client được gửi đến server.
 - Controller nhận yêu cầu và điều hướng chúng đến đúng phương thức xử lý ở Model.
 - Model nhận thông tin, thực thi các yêu cầu sau đó trả kết quả về cho bộ Controller.
 - Controller xử lý kết quả và trả về View tương ứng.

View sau khi nhận kết quả từ Controller sẽ xây dựng các thành phần hiển thị, đưa về Controller để trả kết quả về trình duyệt client và hiển thị cho người dùng.

## Mô hình MVC có ưu điểm và nhược điểm gì?
**Ưu điểm:**
 - Thể hiện tính chuyên nghiệp trong lập trình, phân tích thiết kế: Do quy trình được chia thành các thành phần độc lập nên giúp phát triển ứng dụng nhanh, đơn giản, dễ nâng cấp, bảo trì.
 - Trình tự xử lý rất rõ ràng
 - Mô hình MVC quy hoạch các class/function vào các thành phần riêng biệt **Controller - Model - View**, việc đó làm cho quá trình phát triển - quản lý - vận hành - bảo trì web diễn ra thuận lợi hơn, tạo ra được các chức năng chuyên biệt hóa đồng thời kiểm soát được luồng xử lý.
 - Tạo mô hình chuẩn cho dự án, khi người có chuyên môn ngoài dự án tiếp cận với dự án dễ dàng hơn.

**Nhược điểm:**

Đối với dự án nhỏ thì việc áp dụng mô hình MVC gây cồng kềnh, tốn thời gian trung chuyển dữ liệu giữa các thành phần.

## Mô hình MVC được triển khai như thế nào?
### Triển khai mô hình MVC với Java
Trong ngữ cảnh Lập trình Java, Mô hình bao gồm các lớp Java đơn giản. View hiển thị dữ liệu và Controller bao gồm các máy chủ. Sự tách biệt này dẫn đến các yêu cầu của người dùng được xử lý như sau:

1) Trình duyệt trên máy khách sẽ gửi yêu cầu cho một trang tới bộ Controller có trên máy chủ.
2) Bộ Controller thực hiện hành động gọi mô hình, do đó, lấy dữ liệu cần thiết để đáp ứng yêu cầu.
3) Bộ Controller sau đó cung cấp dữ liệu được truy xuất để xem.
4) View được hiển thị và gửi lại cho khách hàng để trình duyệt hiển thị.
Mình lấy ví dụ ứng dụng web dựa trên mẫu thiết kế MVC được tạo như sau:
 - Course Class: hoạt động như model layer.
 - CourseView Class: định nghĩa view layer.
 - CourseController Class: hoạt động như một bộ controller.

**Phần Model:**
Trong mẫu thiết kế MVC, *Model* là lớp dữ liệu xác định logic nghiệp vụ của hệ thống và cũng đại diện cho trạng thái của ứng dụng. Các đối tượng mô hình lấy và lưu trữ trạng thái của mô hình trong cơ sở dữ liệu.
```sql
package MyPackage;
 
public class CourseController {
       private Course model;
       private CourseView view;
 
       public CourseController(Course model, CourseView view){
          this.model = model;
          this.view = view;
       }
 
       public void setCourseName(String name){
          model.setName(name);      
       }
 
       public String getCourseName(){
          return model.getName();       
       }
 
       public void setCourseId(String id){
          model.setId(id);      
       }
 
       public String getCourseId(){
          return model.getId();     
       }
 
       public void setCourseCategory(String category){
              model.setCategory(category);      
       }
 
           public String getCourseCategory(){
              return model.getCategory();       
       }
       public void updateView(){                
          view.printCourseDetails(model.getName(), model.getId(), model.getCategory());
       }    
    }

```

**Lớp View:**
Lớp này của mẫu thiết kế MVC đại diện cho đầu ra của ứng dụng hoặc giao diện người dùng. Nó hiển thị dữ liệu được lấy từ lớp mô hình bởi bộ Controller và trình bày dữ liệu cho người dùng bất cứ khi nào được yêu cầu.
```sql
package MyPackage;
 
public class CourseView {
       public void printCourseDetails(String CourseName, String CourseId, String CourseCategory){
          System.out.println("Course Details: ");
          System.out.println("Name: " + CourseName);
          System.out.println("Course ID: " + CourseId);
          System.out.println("Course Category: " + CourseCategory);
       }
    }
 
```
Ý nghĩa đoạn code này chỉ đơn giản là để in các giá trị lên Controller. Tiếp theo chúng ta thực hiện Controller của ứng dụng web.

**Lớp Controller:**
Bộ Controller nhận các yêu cầu của người dùng từ lớp xem và xử lý chúng, bao gồm các xác nhận cần thiết. Các yêu cầu sau đó được gửi đến mô hình để xử lý dữ liệu. Khi chúng được xử lý, dữ liệu sẽ được gửi lại cho bộ Controller và sau đó hiển thị trên màn hình.
```sql
package MyPackage;
 
public class CourseController {
       private Course model;
       private CourseView view;
 
       public CourseController(Course model, CourseView view){
          this.model = model;
          this.view = view;
       }
 
       public void setCourseName(String name){
          model.setName(name);      
       }
 
       public String getCourseName(){
          return model.getName();       
       }
 
       public void setCourseId(String id){
          model.setId(id);      
       }
 
       public String getCourseId(){
          return model.getId();     
       }
 
       public void setCourseCategory(String category){
              model.setCategory(category);      
       }
 
           public String getCourseCategory(){
              return model.getCategory();       
       }
       public void updateView(){                
          view.printCourseDetails(model.getName(), model.getId(), model.getCategory());
       }    
    }
 
```
**Lớp Java chính:**
Chúng ta hãy gọi lớp này là MVCPotypeDemo.java. Kiểm tra mã dưới đây:
```sql
package MyPackage;
 
public class MVCPatternDemo {
       public static void main(String[] args) {
 
          //fetch student record based on his roll no from the database
          Course model  = retriveCourseFromDatabase();
 
          //Create a view : to write course details on console
          CourseView view = new CourseView();
 
          CourseController controller = new CourseController(model, view);
 
          controller.updateView();
 
          //update model data
          controller.setCourseName("Python");
          System.out.println("nAfter updating, Course Details are as follows");
 
          controller.updateView();
       }
 
       private static Course retriveCourseFromDatabase(){
          Course course = new Course();
          course.setName("Java");
          course.setId("01");
          course.setCategory("Programming");
          return course;
       }
   
 }

```
Lớp trên lấy dữ liệu khóa học từ hàm sử dụng người dùng nào nhập vào tập các giá trị. Sau đó, nó đẩy các giá trị đó vào Model Course Class. Sau đó, nó khởi tạo chế độ xem mà chúng ta đã tạo trước đó trong bài viết. Hơn nữa, nó cũng gọi lớp CourseContoder và liên kết nó với lớp Course và lớp CourseView. Phương thức updateView () là một phần của bộ Controller sau đó cập nhật chi tiết Course Class trên Controller.

Kết quả đầu ra trước và sau khi thực hiện cập nhật sẽ là:

<div align="center">

  ![Picture 3](./Picture3.png) 

</div>

## Triển khai mô hình MVC với PHP
Đối với mô hình MVC tiêu chuẩn thì View sẽ được khởi tạo, sau đó chỉ định đến Controller và Model, hiển thị trở lại View. Người sử dụng sẽ tương tác với View và kích hoạt hoạt động trong Controller. Ứng dụng hello world với mô hình MVC bằng ngôn ngữ PHP sẽ như sau:
```PHP
class Model {
    public $text;
    public function __construct() {
        $this->text = 'Hello world!';
    }
}
class View {
    private $model;
    public function __construct(Model $model) {
        $this->model = $model;
    }
    public function output() {
        return '<a href="mvc.php?action=textclicked">' . $this->model->text . '</a>';
    }
 }
class Controller {
    private $model;
    public function __construct(Model $model) {
        $this->model = $model;
    }
}
 //initiate the triad
$model = new Model();
//It is important that the controller and the view share the model
$controller = new Controller($model);
$view = new View($model);
if (isset($_GET['action'])) $controller->{$_GET['action']}();
echo $view->output();

```
Chương trình sẽ thực hiện hiển thị lên trang web từ "Hello world!". Khi người sử dụng nhấn vào từ này thì "Hello world" sẽ chuyển thành "Text updated", "Text updated" sẻ hiển thị lên trang web.

Đầu tiên, thêm một liên kết vào View. Bạn có thể hiểu việc này như thêm một cuộc gọi lại vào bộ Controller từ View để gọi ra 1 hàm đơn giản. Do đây không phải là một tùy chọn trên web nên cách duy nhất để truy cập bộ Controller là gọi một yêu cầu HTTP khác.

Trên cuộc gọi lại (yêu cầu thứ hai), tất cả các thành phần phải được tái khởi tạo. Một số dòng lệnh được thêm vào để định tuyến cho hoạt động của bộ Controller. Ý nghĩa của cả đoạn code này là gọi hành động của bộ Controller có liên quan (được chỉ định bởi `$ _GET ['action']`) dựa trên tương tác của người dùng.
Cuối cùng là thêm vào sự kiện "Text updated" làm hành động cho bộ Controller.

Sau đây là kết quả khi chạy chương trình:

<div align="center">

  ![Picture 4](./Picture4.png) 

</div>

<div align="center">

  ![Picture 5](./Picture5.png) 

</div>

Tham khảo đoạn [chương trình](https://r.je/mvc.phps) đầy đủ và kết quả build [tại đây](https://r.je/mvc.php).

## Mô hình MVC sẽ giúp bạn phát triển sự nghiệp như thế nào?
Mô hình MVC rất phổ biến trong lập trình. Rất nhiều công ty đang xây dựng nền tảng công nghệ của họ trên mô hình này như: Microsoft, GoDaddy, Dell Visual Studio. Chính vì thế, Bạn nên tìm hiểu nhiều về mô hình MVC trước khi gia nhập bất kỳ công ty công nghệ nào.

Hơn nữa, nên việc hiểu rõ được MVC, bạn sẽ dễ dàng học sử dụng các mô hình tiên tiến khác. Những kỹ năng này sẽ giúp bạn tăng điểm trong mắt các nhà tuyển dụng. Thực tế nhất, mô hình này giúp bạn lập trình “đẹp hơn”, nhanh hơn và tiết kiệm công sức hơn. 

Các tài liệu học tập dành cho bạn:

Sách: [ASP.NET MVC2](https://www.google.com/url?sa=i&url=https%3A%2F%2Fwww.amazon.in%2FBuilding-Single-Page-ASP-NET-Angular-ebook%2Fdp%2FB00TQXRQKY&psig=AOvVaw3cHwpiKloyTTZcwKjp_fl0&ust=1588868087597000&source=images&cd=vfe&ved=0CA0QjhxqFwoTCKjPl47Rn-kCFQAAAAAdAAAAABAD) (Rahul Sahay). 

Bài giảng: [Tutorial MVC5](http://www.asp.net/mvc/tutorials/mvc-5/introduction/getting-started). 

Videos: https://www.youtube.com/watch?v=-pzwRwYlXMw.


Tham khảo:

https://viblo.asia/p/doi-dieu-ve-mo-hinh-mvc-E375z0vJZGW.

https://lmt.com.vn/lap-trinh/tim-hieu-php-mysql/360-tim-hieu-mo-hinh-mvc-la-gi.html#prettyPhoto.

https://blogloi.com/mo-hinh-mvc-la-gi-uu-diem-cua-mvc-nhu-nao/.
https://r.je/mvc-in-php.

https://timoday.edu.vn/mo-hinh-mvc-trong-phat-trien-ung-dung-web/.
