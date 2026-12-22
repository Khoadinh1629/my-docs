# jQuery – Bí quyết giúp công việc lập trình web của bạn đơn giản hơn
*Description:* Bạn cảm thấy mệt mỏi khi phải viết những đoạn code dài dòng hoặc lặp đi lặp lại một vài thao tác chán ngắt trên Javascript, CSS chỉ để làm nên các hiệu ứng của một website? Hãy để jQuery làm đơn giản cuộc sống lập trình viên web của bạn.

<div align="center">

  ![Picture 1](./Picture1.png) 

</div>

## jQuery là gì?
jQuery là một thư viện được xây dựng từ Javascript mã nguồn mở miễn phí và rất phổ biến trong cộng đồng lập trình. Nó được tạo bởi John Resig vào năm 2006 với phương châm giúp lập trình viên dễ ứng dụng JavaScript vào website hơn.

jQuery được tích hợp nhiều module khác nhau từ module hiệu ứng cho đến module truy vấn selector. jQuery được sử dụng bởi hơn 52% trong 10.000 truy cập nhiều nhất trên tổng số website trên thế giới (trừ những website sử dụng JS Framework).

## Lý do bạn nên sử dụng jQuery
Bạn tự hỏi tại sao nên sử dụng jQuery? Câu trả lời sẽ là:
 - Nó rất nhanh và có khả năng mở rộng.

 - Nó tạo điều kiện cho người dùng viết các mã chức năng liên quan đến giao diện người dùng bằng các dòng tối thiểu.
 
 - Cải thiện hiệu suất.

 - Các ứng dụng web tương thích của trình duyệt có thể được phát triển.

 - Nó sử dụng hầu hết các tính năng mới của các trình duyệt mới.

Để hiểu nhanh về sự khác biệt trong lập trình giữa javascript thuần và jQuery và từ đó bạn thấy được ưu điểm, hãy xem xét ví dụ sau đây:

Giả sử bạn muốn người dùng nhận được một lời cảm ơn vì đã đăng ký thông báo xác nhận của người dùng khi họ tự thêm vào danh sách email của trang web của bạn. Nếu sử dụng Javascript, bạn sẽ viết thế này:
```javascript
window.onload = initAll;
function initAll() {
document.getElementById(“submit”).onclick = submitMessage;
}
function submitMessage() {
var greeting = document.getElementById(“name”).getAttribute(“value”);
document.getElementById(“headline”).innerHTML = “Thank you for joining our email list,” + greeting;
return false;
}

```

Thật là tốn nhiều sức cho một chức năng cơ bản như vậy. Tuy nhiên, bằng cách sử dụng các đoạn mã jQuery, cuối cùng bạn sẽ đơn giản hóa nó thành:
```javascript
$(“#submit”).click(function () {
var greeting = $(“#name”).val();
$(“#headline”).html(“Thank you for joining our email list, ” + greeting);
return false;
});

```

Tập lệnh jQuery dễ quản lý hơn này sẽ gửi yêu cầu đến thư viện jQuery mà bạn có thể cài đặt trên trang web của riêng mình hoặc sử dụng qua Google bằng cách bao gồm một liên kết jQuery đến các thư viện được lưu trữ trong mã của Google. (Mình sẽ trình bày ở phần sau)

jQuery sau đó đáp ứng yêu cầu của bạn và thực hiện chức năng được yêu cầu cho người dùng của bạn. Cách tiếp cận (JavaScript hoặc jQuery) sẽ tạo ra một thông báo cảm ơn của bạn, nhưng một tập lệnh jQuery sẽ đưa bạn đến đó nhanh hơn và hiệu quả hơn. Hơn nữa, bạn sẽ có thể sử dụng lại hàm jQuery này bất cứ khi nào có cùng nhu cầu trong dự án phát triển web này hoặc bất kỳ dự án phát triển web nào khác mà bạn làm việc. Thật tiện lợi và nhanh chóng phải không nào?

### Các tính năng của jQuery
Mọi tính năng của jQuery thực ra nó bao bọc các lệnh, hàm của JavaScript nên để hiểu jQuery bạn cần hiểu về HTML cơ bản cũng như CSS cơ bản trước cái đã. Các tính năng chính jQuery cung cấp gồm:

 - Tương tác với HTML/DOM.
 - Tương tác với CSS.
 - Bắt và xử lý sự kiện HTML.
 - Các hiệu ứng và chuyển động trong HTML.
 - AJAX (Asynchronous JavaScript and XML).
 - JSON parsing.
 - Các tiện ích xây dựng sẵn.
 - Các phương thức xử lý sự kiện HTML.
 - Khả nẳng mở rộng thông qua các plug-in.

### Các phiên bản của jQuery
jQuery được phát hành vào tháng 1 năm 2006 bởi John Resig tại BarCamp NYC. Theo thời gian, trải qua nhiều giai đoạn phát triển, jQuery ngày càng được đầu tư để hoàn thiện hơn. Phiên bản ưa chuộng nhất cũng chính là phiên bản mới nhất 3.5.0. Dưới đây là quá trình phát triển:

<div align="center">

  ![Picture 2](./Picture2.png)

</div>  

## Tải jQuery như thế nào?
Để sử dụng jQuery trong trang HTML, bạn cần đảm bảo trang HTML của mình load chính xác thư viện jQuery bằng cách sử dụng thẻ `<script> ở phần <head> của HTML`.
```html
<html>
    <head>
        <script src="file-jquery.js"></script>
    </head>
    <body>
        ....
    </body>
</html>

```

Cách 1 : tải về file js thư viện tại jQuery download (nên chọn bản đã nén có chữ .min.js), bạn sẽ phải đặt nó trên máy chủ web ở đâu đó, để các trang web của bạn có thể tham chiếu nó từ thẻ `<script> bằng cách sử dụng mã HTML`. Ví dụ:
```html
<script type = "text / javascript"
        src = "/ jquery-dir / 3.5.0 / jquery.min.js"> </ script>

```

Ví dụ này giả định rằng bạn đã đặt tệp JavaScript JQuery trong ứng dụng web của bạn, trong thư mục
```javascript
$ {webapp-root-dir} /jquery-dir/ 3.5.0
Trong đó ${webapp-root-dir}là thư mục gốc của ứng dụng web của bạn.
```

Cách 2: Một cách dễ dàng hơn để đưa JQuery vào các trang web của bạn là bạn dùng luôn từ các CDN (Content Delivery Network). Làm như vậy có hai ưu điểm:

 1) Ứng dụng web của bạn được giảm bớt lưu lượng truy cập từ bản tải xuống JQuery, khi các trang của bạn được truy cập.

 2) Có nhiều khả năng trình duyệt máy khách đã có tệp JQuery được lưu trong bộ nhớ cache, từ các lần truy cập trước đó đến các trang web khác cũng tham chiếu JQuery.

Lấy link phiên bản jQuery tại jQuery Google, sau đó tích hợp vào Website bằng mã HTML sau:
```javascript
<script type = "text / javascript"
 src = "http://ajax.googleapis.com/ajax/libs/jquery/3.5.0/jquery.min.js">
</ script>

```
Hoặc lấy link phiên bản jQuery tại jQuery Microsoft, sau đó tích hợp vào Website bằng mã HTML sau:
```javascript
<script type = "text / javascript"
 src = "http://ajax.aspnetcdn.com/ajax/jquery/jquery-3.5.0.js">
</ script>

```

### Jquery căn bản
Khi sử dụng jQuery, bạn cần chọn các phần tử (query) sau đó thực hiện các hành động (action) trên chúng, đây là cú pháp bạn sẽ phải thuộc lòng và thay thế nó bằng các phần tử thích hợp khi làm việc với jQuery:
```javascript
$("selector").action()
```

Trong đó:
- `$` là ký hiệu cho biết bạn truy cập jQuery. Hàm `$(  )` (hoặc hàm `Jquery(  )` ) là một Jquery Object, trong cặp `( )` là một chuỗi tham số, có thể là [CSS Selector](http://www.w3schools.com/cssref/css_selectors.asp)
- (selector) phần tìm phần tử HTML, theo cách chọn phần tử như đã biết trong CSS (xem thêm [chọn phần tử HTML](https://xuanthulab.net/selector-chon-phan-tu-trong-css.html)). Ví dụ chọn tất cả các phần tử `p` là `$('p')`, ví dụ chọn phần tử có id là examp là `$('#examp')`, ví dụ chọn các phần tử có class là examclass là `$('.examclass').
- `action()` là các hành động trên phần tử đã chọn, là các hàm mà jQuery cung cập, bạn sẽ học dần các hàm này trong tài liệu mình sẽ chia sẻ.

Dưới đây là các jQuery Selector quan trong hay được sử dụng:
| No. | Selector | Mô tả |
| :--- | :--- | :--- |
| 1) | `Name` | Nó chọn tất cả các phần tử khớp với tên phần tử đã cho. |
| 2) | `#ID` | Nó chọn một phần tử duy nhất khớp với `id` đã cho. |
| 3) | `.Class` | Nó chọn tất cả các phần tử phù hợp với `class` đã cho. |
| 4) | `Universal (*)` | Nó chọn tất cả các phần tử có trong DOM. |
| 5) | `Multiple Elements A,B,C` | Nó chọn các kết quả kết hợp của tất cả các selector được chỉ định `A`, `B` và `C`. |

Vài ví dụ bạn hình dung nhé:
```javascript
$("p").hide();      // ẩn đi tất cả các thẻ p
$(".demo").hide();  // ẩn đi các phần tử có class="demo"
$("#demo").hide()   // ẩn đi phần tử có id="demo"
```

### Viết chương trình đầu tiên của bạn với jQuery.
Để bắt đầu minh sẽ chuẩn bị một ví dụ minh họa dưới đây.
Chuẩn bị 1 tài liệu HTML mẫu như sau:

Để bắt đầu minh sẽ chuẩn bị một ví dụ minh họa dưới đây.
Chuẩn bị 1 tài liệu HTML mẫu như sau:
```html
<html>
 
<head>
 
    <title>Jquery cho newbie</title>
 
    <script type=”text/javascript” src=”path/…/jquery-latest.js”></script>
 
</head>
 
<body>
 
    <button id=”button” href=”#”>click me</button>
 
    <p class=”para”>Hello, the jQuery is quite easy for you, isn’t it </p>
 
</body>
 
</html>

```

 Kế tiếp mình sẽ chèn thêm đoạn jQuery này vào tài liệu HTML trên, chèn trong cặp thẻ `<head>` nhé.
 ```html
<script type=”text/javascript”>
    $(document).ready(function(handler ) {
 
        $(“#button”).click(function(handler) {
 
            $(“p”).fadeOut();
 
        });
 
    });
</script>

```
Kết quả của đoạn mã trên là khi bạn click vào button **“click me”** thì đoạn văn bản ở sau nó sẽ bị mờ dần và ẩn đi.

**Giải thích chương trình:**

Đầu tiên cũng là thao tác cơ bản nhất của Jquery: bạn chọn một một phần tử trong cấu trúc DOM (Document Object Model) của tài liệu html bằng cách sử dụng hàm `$(  )`. Ở ví dụ trên chính là `$(document)`, `$(“#button”)`, `$(“p”)`. Rõ ràng bạn có thể hướng tới các thành phần trong tài liệu html một cách thật dễ dàng bằng cách tận dụng kiến thức về CSS vì các Jquery Selector có cùng cấu trúc và cú pháp như CSS Selector. Và bằng cách đó bạn hoàn toàn có thể định dạng và thay đổi giao diện của một trang web giống như cách mà CSS đã làm và yên tâm rằng nó hiển thị tốt trên tất cả các trình duyệt. Đây cũng là một ưu điểm của jquery so với CSS.

Hàm `fadeOut()` trong ví dụ trên tạo hiệu ứng ẩn mờ dần cho thành phần được chọn. Chi tiết về những hàm tạo hiệu ứng cũng như những hàm khác các bạn có thể xem đầy đủ tại trang chủ của nó http://api.jquery.com/ và tra cứu khi cần.

Một điều bạn nên chú ý nữa đó là hàm `$(document ).ready()`. Hàm này đảm bảo cho tất cả mã Jquery đặt trong nó được thực thi sau khi toàn bộ tài liệu html được tải xong.

Các sự kiện như *click*, *blur*, *focus*…. Cũng như những hiệu ứng *fadeOut*, *hide*, *fadeIn*,… các bạn sẽ được tiếp xúc nhiều khi làm việc với Jquery, hãy đọc và tìm hiểu những tài liệu sau tớ chia sẻ với các bạn là các bạn sẽ biết chúng được sử dụng như thế nào.


## Tài liệu học dành cho bạn.
Nếu chỉ bài viết này thì mình không thể nào hướng dẫn hết cho các bạn jQuery từ A tới Z được nên cách tốt nhất là bạn nên tự học, mình chỉ trình bày các khái niệm căn bản giúp bạn làm quen với jQuery mà thôi. Dưới đây là những nguồn học jQuery miễn phí tốt nhất, lẽ dĩ nhiên là bạn có kiến thức Javascript căn bản cái đã:

[jQuery Documentation](https://learn.jquery.com/)  
[Học jQuery tại W3Schools](http://www.w3schools.com/jQuery/)  
[jQuery căn bản của izWebz](http://www.izwebz.com/featured/gioi-thieu-v-jquery/)  
[Serie video học jQuery của Hoctudau](https://www.youtube.com/playlist?list=PL6E95610A1EBD0701)

Mình nghĩ với những nguồn đó bạn có thể thành “Master” jQuery rồi đó. Hãy nhớ rằng jQuery rất dễ học nên bạn không cần quá lo lắng về nó.

## Kết luận.
Bài viết này trình bày một số khái niệm căn bản về Jquery, cách cài đặt và ví dụ về việc áp dụng thư viện vào chương trình của bạn. Chúc các bạn tìm thấy được những điều bổ ích từ bài viết và khai thác được các tính năng mà bộ thư viện jQuery cung cấp để cải thiện hiệu suất làm việc của bạn.

Tham khảo:

https://www.smashingmagazine.com/2008/09/jquery-examples-and-best-practices/.

https://thachpham.com/web-development/javascript/huong-dan-jquery-can-ban.html.

http://tutorials.jenkov.com/jquery/installation.html.
