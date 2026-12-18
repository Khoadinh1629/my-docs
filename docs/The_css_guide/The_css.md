# Ngôn ngữ CSS – công cụ tạo nên vẻ đẹp cho trang web của bạn
*Description:* Trong ngành lập trình Web tầm quan trọng của HTML và JavaScript là không ai có thể phủ nhận, nhưng để những trang web, những email của bạn chuyên nghiệp hơn, được bè bạn, động nghiệp trầm trồ, hãy tìm đến ngôn ngữ CSS.

<div align="center">

  ![Picture 1](./Picture1.png)

</div>

## CSS là gì?
CSS (Cascading Style Sheets) là một kiểu ngôn ngữ định kiểu được dùng để miêu tả định dạng hoặc cách trình bày của các tài liệu viết bằng một ngôn ngữ đánh dấu như HTML và XHTML. Nói một cách dễ hiểu, CSS là ngôn ngữ thực hiện các công việc tô điểm hình thức bề ngoài cho các website, email... mà bạn đã viết, khiến nó bắt mắt, chiếm được sự chú ý lẫn quan tâm của khách hàng hơn một trang web, email trần trụi, khô cứng. Từ đó đem lại cơ hội để nhiều khách hàng tìm kiếm đến hơn.
CSS được đề xuất bởi lập trình viên Håkon Wium Lie và được phát triển bởi W3C (World Wide Web Consortium) vào năm 1996. Lý do ra đời của CSS rất đơn giản là vì hầu hết ngôn ngữ đánh dấu, như HTML, không được thiết kế để gắn tag để giúp định dạng trang web, bạn chỉ có thể dùng nó để “đánh dấu” lên site. Những tag như `<font>` được ra mắt trong HTML phiên bản 3.2 gây rất nhiều rắc rối cho lập trình viên và vì website có nhiều font, màu nền, phong cách khác nhau nên viết lại code cho trang web là cả một quá trình dài, cực nhọc. Vì vậy, CSS được W3C tạo ra là để giải quyết những vấn đề như thế này.

### Những phiên bản của CSS?
CSS kề từ lúc hình thành đến nay đã có nhiều phiên bản khác nhau, phiên bản càng mới càng có thêm nhiều tính năng, và nếu có bất kỳ lỗi nào cũng sẽ được fix gọn gàng như:

Phiên bản CSS 1: được xuất bản vào ngày 17 tháng 12 năm 1996, với các chức năng như: đổi kiểu chữ và nhấn mạnh chữ, tùy chỉnh được màu của văn bản và các yếu tố khác, căn lề, viền, đệm, nhận dạng duy nhất và phân loại chung các nhóm thuộc tính. Hiện nay W3C không còn duy trì CSS 1 nữa.
Phiên bản CSS 2: phát triển vào tháng 5 năm 1998. Nó là phiên bản nâng cấp từ CSS1 và hiện tại cũng không còn được W3C duy trì nữa.

Phiên bản CSS 3: bản nháp CSS 3 sớm nhất đã được xuất bản vào tháng 6 năm 1999. CSS3 là phiên bản thay thế hoàn toàn các người tiền nhiệm của nó khi được chia thành nhiều tài liệu riêng biệt gọi là “module” thuận tiện cho người dùng. Bên cạnh đó, nó giới thiệu các bộ chọn và thuộc tính mới cho phép linh hoạt hơn với bố cục và trình bày trang. Đây là phiên bản hiện được ưa chuộng.

Phiên bản CSS 4: phiên bản kế thừa CSS 3 “vừa ra lò”  hiện vẫn đang được cập nhật, phát triển và được dự đoán sẽ có rất nhiều phương thức mới được thêm vào như: Mutability, Hyperlink...

### CSS đem đến trang web của bạn nét chấm phá riêng biệt
Các lợi ích mà CSS có thể đem đến cho website của bạn rất dễ nhận thấy, hãy so sánh từng cặp hai trang web sau:

<div align="center">

  ![Picture 2](./Picture2.png)

</div>  

Các trang web áp dụng CSS (Trái) và không áp dụng CSS (Phải)

Bạn cảm thấy trang web nào bắt mắt hơn và dễ gây ấn tượng với khách hàng hơn? Chắc chắn không phải là những trang web được viết trơ trọi, đơn sơ bằng HTML chỉ có chữ với chữ phải không? Không những thế các button nằm “tràn lan” còn gây nên thiện cảm không tốt của những người ghé thăm trang web của bạn. Nếu xem HTML là bộ khung cho trang web thì CSS sẽ “thêm da, thêm thịt”, khiến trang web bắt mắt hơn. Không những thế, mã nguồn của trang Web được CSS tổ chức theo trật tự nên gọn gàng hơn, tách bạch nội dung của trang Web và định dạng hiển thị, dễ dàng cho việc cập nhật nội dung và hạn chế tối thiểu việc làm rối mã HTML.

<div align="center">

  ![Picture 3](./Picture3.png)

</div>  

CSS tạo ra kiểu dáng sinh động cho cấu trúc trang web của bạn.

Lợi ích thứ hai của CSS là tạo ra các kiểu dáng (the styles) có thể áp dụng cho nhiều trang Web, giúp tránh phải lặp lại việc định dạng cho các trang Web giống nhau. CSS giúp bạn có nhiều styles trên một trang web HTML, vì vậy đem đến cho bạn khả năng điều chỉnh trang gần như vô hạn tùy vào trí tưởng tượng của bạn.

Một lợi ích nữa là CSS giúp bạn định kiểu mọi thứ trên một file khác, bạn có thể tạo phong cách trước rồi sau đó tích hợp file CSS lên trên cùng của file HTML. Việc này giúp HTML markup rõ ràng và dễ quản lý hơn nhiều.Tóm lại,với CSS bạn không cần lặp lại các mô tả cho từng thanh phần. Nó tiết kiệm thời gian, làm code ngắn lại để bạn có thể kiểm soát lỗi dễ dàng hơn.

## Đến với CSS
Phần này sẽ cung cấp một số khái niệm căn bản nhất của CSS để bạn có thể hình dung cách viết và sử dụng ngôn ngữ này.

### Cấu trúc, bố cục của một đoạn CSS 
Bố cục CSS chủ yếu dựa vào mô hình hộp . Mỗi khối chiếm khoảng trống trên trang của bạn có các thuộc tính như:

<div align="center">

  ![Picture 4](./Picture4.png)

</div>

Bố cục CSS chủ yếu dựa vào mô hình hộp.
●	padding (vùng đệm): không gian xung quanh nội dung (ví dụ: xung quanh đoạn văn bản).
●	border (đường viền): đường liền nằm ngay bên ngoài phần đệm.
●	margin (lề): khoảng cách xung quanh bên ngoài của phần tử.
Cấu trúc một đoạn CSS bao gồm 4 phần như thế này:


```CSS
Vùng chọn {
   thuộc tính : giá trị;
   thuộc tính: giá trị;
   .....
}
```

<div align="center">

    ![Picture 5](./Picture5.png)

    *Hình: Cấu trúc của chương trình CSS

</div>

Toàn bộ cấu trúc được gọi là một **bộ quy tắc** có ý nghĩa như sau:

*Bộ chọn (Selector)*: Tên phần tử HTML bắt đầu của bộ quy tắc. Nó chọn (các) phần tử được tạo kiểu (trong trường hợp này là phần tử `p`). Để tạo kiểu cho một phần tử khác, chỉ cần thay đổi bộ chọn.

*Tuyên bố (Declaration)*: Một quy tắc duy nhất như: `color: red`; xác định thuộc tính của phần tử nào bạn muốn tạo kiểu.

*Thuộc tính (Properties):* Những cách mà bạn có thể tạo kiểu cho một phần tử HTML. (Trong trường hợp này, color là một thuộc tính của phần tử `<p>`.) Trong CSS, bạn chọn thuộc tính nào bạn muốn tác động trong quy tắc của mình.

*Giá trị thuộc tính:* Ở bên phải của thuộc tính sau dấu hai chấm(:), chúng ta có giá trị thuộc tính, mà chọn một trong số nhiều lần xuất hiện có thể cho một thuộc tính cụ thể (color có rất nhiều giá trị ngoài red).

Về danh sách các thuộc tính của CSS bạn có thể xem qua trang tham khảo của nhà phát triển Mozilla:  

https://developer.mozilla.org/en-US/docs/Web/CSS/Reference.


### Cách nhúng CSS vào website
Tiếp theo, để CSS có thể thực thi trên website hoặc tài liệu HTML của bạn thì bạn phải tiến hành nhúng CSS vào website. Nếu không, các định dạng CSS sẽ không ảnh hưởng đến các trình duyệt hoặc tài liệu HTML này. Nói về nhúng CSS vào website thì chúng ta có 3 cách là:

- Inline CSS – Nhúng trực tiếp vào tài liệu HTML thông qua cặp thẻ `<style> </style>`.

- Internal CSS –  dùng thẻ `<style>` bên trong thẻ `<head>` của HTML để tạo ra nơi viết mã CSS.

- External CSS – Tạo một tập tin .css riêng và nhúng vào tài liệu HTML thông qua cặp thẻ `<link>`.


1) Inline CSS

Ta đặt thuộc tính style vào thẻ mở của phần tử HTML, giá trị của thuộc tính style là các cặp thuộc tính định dạng CSS. Mã CSS chỉ tác động nên chính phần tử đó.

Ví dụ:
```CSS
<img src="http://webcoban.vn/image/h2.jpg" style="width:200px;height:100px">

```

2) Internal CSS

Ta đặt các cặp thuộc tính định dạng CSS vào bên trong cặp thẻ `<style type="text/css"></style>`
Cặp thẻ `<style type="text/css"></style>` thì được đặt bên trong cặp thẻ `<head></head>`

Ví dụ:
```CSS
<!DOCTYPE html>
<html>
    <head>
        <style type="text/css">
            img{
                width:400px;
                height:400px;
            }
        </style>
    </head>
    <body>
        <img src="../image/h2.jpg">
    </body>
</html>

```

Để định dạng cho một phần tử, ta sử dụng cú pháp:
```CSS
element {
    property1 : value;
    property2 : value;
    property3 : value;
    ....
    propertyN : value;
}

```
Ví dụ:

```CSS
<!DOCTYPE html>
<html>
    <head>
        <style type="text/css">
            h1{
                color:red;
            }
            h2{
                color:blue;
                font-size:50px;
                background-color:gray;
            }
            h3{
                color:green;
                font-size:70px;
                font-family:Courier;
                text-align:center;
            }
        </style>
    </head>
    <body>
        <h1>heading 1</h1>
        <h2>heading 2</h1>
        <h3>heading 3</h1>
    </body>
</html>

```

3) External CSS

Với External CSS: Ta đặt các thuộc tính định dạng vào bên trong tập tin CSS, tập tin này độc lập với file HTML (thường đặt phần mở rộng là css) sau đó dùng thẻ link `<link rel="stylesheet" type="text/css" href="đường dẫn đến tập tin CSS">` đặt ở phần head (cặp thẻ `<head></head>` của tập tin HTML) để nhúng tập tin CSS vào trang web. Ví dụ: một tập tin changeformat.css (nằm cùng cấp với tập tin HTML) có nội dung là:
```CSS
h1 {
    color:red;
    font-size:50px;
    font-family:Courier;
}

```

Giả sử ta thực thi tập tin HTML có nội dung:
```CSS
<!DOCTYPE html>
<html>
    <head>
        <link rel="stylesheet" type="text/css" href="dinhdang.css">
    </head>
    <body>
        <h1>Hello HTML</h1>
    </body>
</html>

```

Thì hình mà trình duyệt sẽ hiển thị là

<div align="center">

  ![Picture 6](./Picture6.png)

</div>

Ví dụ minh họa:


Hãy thực hiện một ví dụ như sau bạn sẽ hiểu  rõ các quy tắc CSS cũng như cách nhúng vào website: Chọn tất cả các phần tử trong đoạn văn bản của 1 trang HTML và chuyển nó thành màu đỏ. 

Bạn truy cập đường link này, tác giả đã cung cấp các bước để tạo nên một trang chủ hoàn chỉnh bằng cấu trúc HTML như sau, bạn có thể làm theo tác giả để có được như hình:

<div align="center">

  ![Picture 7](./Picture7.png)

    *Hình: Trang chủ website được dùng cho ví dụ.

</div>

Trong đường link đó tác giả cung cấp tệp index.html là tệp chứa nội dung toàn bộ trang chủ bạn nhìn thấy trong hình, mình đưa lên đây để các bạn nhìn thấy rõ hơn:
```html
<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8">
    <title>My test page</title>
  </head>
  <body>
    <img src="" alt="My test image">
  </body>
</html> 
```

Đoạn chương trình CSS để chọn và chuyển toàn bộ ký tự thành màu đỏ:
```CSS
p {
  color: red;
}
```


Chúng ta kiểm tra nó bằng cách nhúng External: dán ba dòng CSS này vào một tập tin trong chương trình hiệu chỉnh văn bản của bạn. Mở tập tin *index.html*, để trong thẻ `<head>` và `</head>:<link href="styles/style.css" rel="stylesheet" type="text/css">`
Lưu tập tin *index.html* và tải nó vào trong trình duyệt của bạn. Bạn sẽ thấy như thế này:

<div align="center">

  ![Picture 8](./Picture8.png)

    *Hình: Ví dụ về một đoạn chương trình CSS.
    
</div>    

Nếu đoạn văn bản là màu đỏ, xin chúc mừng. Bạn vừa viết thành công đoạn CSS đầu tiên của mình.

## Học và ứng dụng CSS có khó không?
Đọc đến phần này, các bạn đã có trong tay khái niệm căn bản về CSS. Chắc hẳn câu hỏi tiếp theo trong đầu bạn sẽ là: học và áp dụng CSS có khó không? Câu trả lời là không hề khó. CSS sử dụng cấu trúc tiếng Anh đơn giản để tạo ra một bộ các quy tắc bạn có thể tận dụng. Cú pháp của CSS rất đơn giản. Nó có phần block chọn và block khai báo. Bạn chọn một yếu tố và khai báo làm gì với nó, chỉ có thế thôi!

Các tài liệu hướng dẫn tự học CSS luôn được cập nhật theo phiên bản và hoàn toàn miễn phí. Cộng đồng người dùng của CSS cũng rất rộng lớn, thân thiện và luôn sẵn sàng giúp đỡ bạn bất cứ khi nào bạn gặp một vấn đề. Bạn có thể tham khảo các nguồn sau:

Website nổi tiếng w3school, đây là trang cộng đồng các nhà phát triển web lớn nhất trên thế giới: https://www.w3schools.com/.

Tài liệu CSS tiếng Việt cơ bản (sách dịch): tác giả Wall Pearl

https://voer.edu.vn/pdf/ad288577/1

HTML and CSS design and build websites: tác giả JON DUTKETT:

https://www.fshare.vn/file/WQQ5BU1B7TAO?token=1583297401

Cộng đồng Front-end Việt Nam, link facebook:

https://www.facebook.com/groups/1065116420221723/

## Kết luận
Hãy tổng hợp lại những nội dung cần nhớ về CSS là gì này nhé:

- CSS là ngôn ngữ định kiểu dùng để markup cho ngôn ngữ đánh dấu như HTML để tạo phong cách cho trang web. Đem đến sức hút cho trang web của bạn trước khách hàng.

- Cấu trúc ngôn ngữ CSS gồm bốn phần, bố cục hình hộp và tuân thủ bộ gồm 4 quy tắc. Sau khi viết, để thực thi bạn phải nhúng CSS vào website.

- CSS rất dễ học và có nguồn tài nguyên khổng lồ.

Hy vọng bài viết đem đến các bạn cái nhìn tổng quan về CSS để bạn có thể ngay bây giờ tìm hiểu và tối đa hóa lợi ích cho công việc của mình.

Tham khảo:

https://toidicodedao.com/2018/06/26/css-co-don-gian-de-hoc/.

https://techmaster.vn/posts/33685/hoc-html-va-css-co-ban-den-nang-cao.

https://thachpham.com/web-development/html-css/css-la-gi-va-vai-tro.html.
