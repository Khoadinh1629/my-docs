# .Net Core – framework được yêu thích nhất cho các dự án web nổi tiếng.
*Description:* Năm 2016, Microsoft vừa khiến cộng đồng Open Source dậy sóng bằng việc ra mắt .NET Core 1.0. Nhờ .Net Core mà .NET hiện nay không còn chỉ chạy trên mỗi Windows mà còn chạy được trên Linux và MacOS, đem lại rất nhiều lợi ích cho các anh em developer trên toàn thế giới. Vậy .NET Core là gì và hỗ trợ bạn như thế nào? Chúng ta cùng nhau tìm hiểu nhé.

<div align="center">

  ![Picture 1](./Picture1.png) 

</div>

## .Net Core là gì?
.Net Core là  khung phần mềm máy tính được quản lý miễn phí, mã nguồn mở và đa nền tảng dùng để xây dựng các ứng dụng cho tất cả các hệ điều hành bao gồm: Windows, MacOS, Linux cho các bộ xử lị x64, x86, ARM32 và ARM64 bằng nhiều ngôn ngữ lập trình. Nó là sự kế thừa đa nền tảng cho .NET Framework. Dự án chủ yếu được phát triển bởi Microsoft và được phát hành theo Giấy phép MIT.

Các ngôn ngữ có thể sử dụng với .Net Core :
 - C# : là ngôn ngữ lập trình theo mục đích và hướng đối tượng.
 - F# : là ngôn ngữ lập trình chức năng đa nền tảng, mã nguồn mở. Nó cũng bao gồm lập trình hướng đối tượng và mệnh lệnh.
 - Visual Basic : là ngôn ngữ lập trình có cú pháp đơn giản để xây dựng các ứng dụng hướng đối tượng, an toàn.

Các trình soạn thảo văn bản và môi trường phát triển tích hợp (IDE) có thể sử dụng để lập trình bao gồm: Visual Studio và Visual Studio Code.

### Tại sao nói .Net Core là framework được yêu thích nhất trong thời gian gần đây?
Theo “Kết quả khảo sát của nhà phát triển Stack Overflow 2019”, thực hiện trên 88,883 nhà phát triển phần mềm từ 179 quốc gia trên thế giới, .NET Core là framework được yêu thích nhất trong danh mục framework, Thư viện và Công cụ.

<div align="center">

  ![Picture 2](./Picture2.png) 

</div>

### Các nền tảng (Cross-platform) của .Net Core
**ASP.Net Core:** là phiên bản mã nguồn mở của ASP.NET, chạy trên macOS, Linux và Windows. ASP.NET Core được phát hành lần đầu tiên vào năm 2016 và là một thiết kế lại của các phiên bản ASP.NET trước đây chỉ dành cho Windows. Nó là một open-source mới và là một cross-platform framework cho việc xây dựng những ứng dụng hiện tại dựa trên kết nối đám mây và bao gồm các thành phần theo hướng module nhằm tối thiểu tài nguyên và chi phí phát triển.

*.Net Core command-line interface (CLI): là một chuỗi công cụ đa nền tảng dùng để phát triển, xây dựng, chạy và xuất bản các ứng dụng .Net Core. .Net Core CLI có trong .Net Core SDK. Các lệnh của CLI gồm :
 - Các lệnh cơ bản: new, restore, build, publish, run, test, vstest, pack, migrate, clean, sln, help, store.
 - Các lệnh sửa đổi: add package, add reference, remove package, remove reference, list reference.
 - Các lệnh nâng cao: nuget delete, nuget local, nuget push, msbuild, dotnet install script
 - Các lệnh quản lý công cụ: tool install, tool list, tool update, tool restore (Có sẵn kể từ .Net Core SDK 3.0), tool run (Có sẵn kể từ .Net Core SDK 3.0), tool uninstall.

**Libraries:** Các thư viện nguồn mở làm giảm đáng kể công việc của các nhà phát triển và cho phép họ tạo và quản lý các ứng dụng của họ một cách dễ dàng. Một số thư viện mà mọi nhà phát triển cần biết gồm: Swashbuckle, Polly, AutoMapper, SaasKit, Diagnostics.HealthChecks, MailKit, CacheManager, Dapper, Ocelot, NLog.

**Universal Windows Platform:** là một cấu trúc ứng dụng thống nhất giữa các nền tảng được tạo bởi Microsoft và được giới thiệu lần đầu trong Windows 10. Mục đích của nền tảng phần mềm này là giúp phát triển các ứng dụng kiểu Metro chạy trên cả Windows 10 và Windows 10 Mobile mà không cần phải viết lại ứng dụng cho mỗi nền tảng. Nó hỗ trợ cho việc phát triển các ứng dụng Windows bằng C++, C#, VB.NET, hoặc XAML. API được thực hiện bằng C++, và được hỗ trợ trong C++, VB.NET, C#, và Javascript. Chỉ với Visual Studio 2015, bạn đã có thể sử dụng công nghệ .NET mới nhất để xây dựng các ứng dụng Universal Windows Platform (UWP) chạy trên tất cả các thiết bị Windows 10, bao gồm cả điện thoại di động, máy tính xách tay, Surface Hub, bảng điều khiển Xbox, HoloLens và bất kỳ thiết bị nào khác bạn đã biết đến trên Internet of Things (IoT).

### Các thành phần của .Net Core

<div align="center">

  ![Picture 3](./Picture3.png)

</div>

Cấu trúc của.Net Core.
Như bạn có thể thấy ở trên, .NET Core bao gồm nền tảng .NET Compiler Roslyn, .NET Core runtime CoreCLR, .NET Core framework CoreFX và ASP.NET Core. Chức năng của chúng như sau:
 - CoreCLR: là công cụ thực thi .Net trong .Net Core, thực hiện các chức năng như thu gom và biên dịch rác thành mã máy.
 - CoreFX: là các lớp thư viện nền tảng cho .NET Core. Nó bao gồm các loại của bộ sưu tập, hệ thống tệp, bảng điều khiển, JSON, XML, async và nhiều loại khác.
 - .Net Core runtime: cung cấp một kiểu hệ thống, tải lắp ráp, trình thu gom rác, interop gốc và các dịch vụ cơ bản khác. Các thư viện .Net Core framework cung cấp các kiểu dữ liệu nguyên thủy, các kiểu thành phần ứng dụng và các tiện ích cơ bản.
ASP.Net Core runtime: cung cấp framework để xây dựng các ứng dụng hiện đại, dựa trên đám mây, kết nối internet, như ứng dụng web, ứng dụng IoT và phụ trợ di động.
 - .Net Core SDK và trình biên dịch ngôn ngữ (Roslyn và F#): cho phép phát triển .Net Core
 - Lệnh dotnet: được sử dụng để khởi chạy các ứng dụng .NET Core và các lệnh CLI. Nó chọn và lưu trữ thời gian chạy, cung cấp chính sách và khởi chạy các ứng dụng và công cụ.

### Các phiên bản của .Net Core
Từ khi phiên bản đầu tiên được phát hành năm 2016, .Net Core phát triển đều đặn và nhận được sự tiếp đón nồng nhiệt của cộng đồng lập trình viên. Trong đó, phiên bản ổn định nhất là 3.1.2 rất được ưa chuộng.

| Phiên bản | Ngày phát hành | Phát hành với | Cập nhật mới nhất | Ngày cập nhật mới nhất | Kết thúc hỗ trợ |
| :--- | :---: | :--- | :---: | :---: | :---: |
| .Net Core 1.0 | 27/6/2016 | Visual Studio 2015 Cập nhật 3 | 1.0.16 | 14/5/2019 | 27/6/2019 |
| .Net Core 1.1 | 16/11/2016 | Visual Studio 2017 Phiên bản 15.0 | 1.1.13 | 14/5/2019 | 27/6/2019 |
| .Net Core 2.0 | 14/8/2017 | Visual Studio 2017 Phiên bản 15.3 | 2.0.9 | 10/7/2018 | 1/10/2018 |
| .Net Core 2.1 | 30/5/2018 | Visual Studio 2017 Phiên bản 15.7 | 2.1.17 (LTS) | 18/2/2020 | 21/8/2021 |
| .Net Core 2.2 | 4/12/2018 | Visual Studio 2019 Phiên bản 16.0 | 2.2.8 | 19/11/2019 | 23/12/2019 |
| .Net Core 3.0 | 23/9/2019 | Visual Studio 2019 Phiên bản 16.3 | 3.0.3 | 18/2/2020 | 3/3/2020 |
| .Net Core 3.1 | 3/12/2019 | Visual Studio 2019 Phiên bản 16.4 | 3.1.2 (LTS) | 18/2/2020 | 3/12/2022 |
| .Net 5 | 11/2020 ( Dự kiến) | | 5.0 xem trước 2 | 2/4/2020 | |

## So sánh giữa .Net và .Net Core?
### Sơ lược về .Net (.Net Framework)
.NET là một nền tảng cho phép các ngôn ngữ lập trình khác có thể sử dụng để xây dựng các ứng dụng được phát triển bởi Microsoft. Đây cũng là một nền tảng thực thi ứng dụng và phát triển web chủ yếu trên hệ điều hành Microsoft Windows.

Cốt lõi của nền tảng .NET là một bộ những dòng code được viết sẵn (bởi các lập trình viên Microsoft) mà người dùng có thể sử dụng để tạo ra các phần mềm một cách nhanh chóng hơn. Do đó, nền tảng .NET được xem là một công cụ bổ sung giúp tiết kiệm thời gian xây dựng, triển khai và chạy các ứng dụng và dịch vụ Web. Nó có thư viện lập trình khổng lồ, nâng cao năng suất cho các nhà lập trình, khả năng biến đổi được thông qua một kiến trúc “ghép nối lỏng”, hỗ trợ đa ngôn ngữ, bảo mật cao.

### So sánh đặc điểm nổi bật của .Net Core với .Net
<table>
  <thead>
    <tr>
      <th width="50%">.Net Core</th>
      <th width="50%">.Net</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top">
        Nếu bạn đang phát triển một ứng dụng mới và đang có thời gian để lựa chọn giữa .Net Framework và .Net Core thì .Net Core chính là sự lựa chọn không tồi.<br /><br />
        .Net Core phù hợp cho nhiều nền tảng bao gồm Windows, Linux, hay Mac Os. Cùng với sự hỗ trợ của Visual Studio Code<br /><br />
        Việc deploy các ứng dụng .Net core đơn giản hơn và tiết kiệm nguồn tài nguyên hơn khi kết hợp với Docker Containers hay Azure Kubernetes Service.<br /><br />
        Tốc độ thực thi cũng như khả năng mở rộng ứng dụng chính là những lợi điểm tuyệt vời nhất mà .Net core mang lại<br /><br />
        Microsoft vừa mới phát hành phiên bản mới nhất là .Net core 3.0, với rất nhiều sự cải tiến của .Net Core. Bạn sẽ có cơ hội học hỏi những cái mới và ứng dụng nhiều kỹ thuật hơn do .Net Core đem lại.
      </td>
      <td valign="top">
        Nếu bạn là một lập trình viên về .Net và cần phát triển nhanh một ứng dụng nhưng không đủ thời gian để học .Net Core thì bạn nên chọn .Net Framework.<br /><br />
        Nếu bạn đang cần bảo trì hay nâng cấp ứng dụng .Net có sẵn thì bạn nên chọn .Net Framework. Việc nâng cấp từ hệ thống .Net lên .Net core phải trải qua 1 số công đoạn nhất định.<br /><br />
        Hiện tại, .Net Framework đang dừng lại ở phiên bản 4.8 và có lẽ đây cũng là phiên bản cuối cùng, không có kế hoạch nào để nâng cấp lên phiên bản mới trong tương lai.
      </td>
    </tr>
  </tbody>
</table>

### Sự lựa chọn giữa .Net Framework và .Net Core
**.NET Framework** là lựa chọn tốt hơn nếu bạn:
 - Không có thời gian để tìm hiểu công nghệ mới.
 - Cần một môi trường ổn định để làm việc.
 - Có lịch trình gấp cần làm.
 - Đã có một đội ngũ hiện có với chuyên môn .NET và xây dựng phần mềm sẵn sàng sản xuất.
 - Bạn đã làm việc trên một ứng dụng hiện có và mở rộng chức năng của nó.
 - Không muốn đối phó với các nâng cấp và thay đổi liên tục.
 - Xây dựng các ứng dụng khách Windows bằng Windows Forms hoặc WPF.
**.NET Core** là lựa chọn tốt hơn nếu bạn:
 - Muốn nhắm mục tiêu ứng dụng của bạn trên các hệ điều hành Windows, Linux và Mac.
 - Có tinh thần sẵn sàng học, sai, sửa vì .NET Core vẫn đang trong quá trình hoàn thiện.
 - Cần nhu cầu đa nền tảng (Cross-platform): Nếu mục tiêu là có một ứng dụng có thể chạy được trên tất cả các nền tảng thì lựa chọn tốt nhất trong hệ sinh thái của .Net là .Net Core.
 - Phát triển theo kiểu Microservices: Kiểu xây dựng những ứng dụng phức tạp theo những module có thể tách rời và mỗi module có thể sử dụng những công nghệ khác nhau, framework hay các bộ thư viện khác nhau để phát triển. Nói về việc này, .Net Core chính là sự lựa chọn phù hợp nhất.
 - Khi hệ thống của bạn cần hiệu năng và khả năng mở rộng tốt nhất cho dù bạn có bao nhiêu người dùng thì .NET Core và ASP.NET Core sẽ là trợ thủ sáng giá nhất của bạn.
## Tài liệu tham khảo .Net Core gửi đến bạn
Vì .Net Core là framework còn tương đối khá mới mẻ nên những bậc thầy thực sự về nó cũng không nhiều. Một số khóa học hay mình muốn chia sẻ đến các bạn như sau:

 - Forum ict: 

https://tuhocict.com/huong-dan-tu-hoc-lap-trinh-aspnet-core/

 - Trung tâm Tedu: 

https://tedu.com.vn/khoa-hoc/khoa-hoc-aspnet-core-co-ban-14.html

 - Trung tâm devpro: 

http://devpro.kase.edu.vn/khoa-lap-trinh-net/?gclid=EAIaIQobChMI266k1a-D6QIV3MEWBR2uXQ0TEAAYASAAEgKWNPD_BwE

Sách và giáo trình hay (Có tính phí nhé): [.NET Core in Action](https://www.manning.com/books/asp-net-core-in-action), [Programming ASP.NET Core](https://www.amazon.com/gp/product/150930441X), [Exploring the .NET Core 3.0.](https://www.amazon.com/Exploring-NET-Core-3-0-Runtime/dp/1484251121). 

## Kết luận
Bài viết này giúp các bạn hiểu những khái niệm ban đầu về .NetCore. Đây là framework dễ học, hiện đại và tính linh hoạt cao. Ngoài ra nhu cầu công việc về .Net Core lại rất hứa hẹn. Đây là mức lương trung bình hằng năm của nhà phát triển .Net Core theo Ziprecbeaner:

<div align="center">

![Picture 4](./Picture4.png) 

</div>

Biểu đồ mức lương trung bình của các nhà phát triển .Net Core.
Framework phổ biến, cơ hội nghề nghiệp rộng mở thì còn lý do gì mà không đến với .Net Core ngay hôm nay bạn nhỉ?



Tham khảo:

https://stackoverflow.com/questions/26908049/what-is-net-core.

https://www.google.com/search?q=the+survey+of+net+core&rlz=1C1GCEA_enVN871VN871&source=lnms&tbm=isch&sa=X&ved=2ahUKEwiB09_u0IHpAhVYfXAKHTAiDgMQ_AUoAXoECAsQAw&biw=1536&bih=722#imgrc=5LC-xG4QFj0jWM.

https://dottutorials.net/stats-surveys-about-net-core-future-2020/.  

https://www.c-sharpcorner.com/article/difference-between-net-framework-and-net-core/?fbclid=IwAR3mC3SNqpcLsGPzt4OIW9QnK--aAsSJs6HSDx4bA6WDoMa_3PmVjFqEyiE

https://kb.pavietnam.vn/so-sanh-giua-net-framework-va-net-core.html#Duoi_day_la_mot_so_diem_tong_hop_de_chi_ra_su_khac_biet_giua_Net_Framework_voi_Net_Core
