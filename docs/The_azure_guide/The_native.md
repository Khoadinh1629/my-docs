# Microsoft Azure – Giải pháp điện toán đám mây tối ưu nhất cho doanh nghiệp chuyển đổi số

<p align="center">
  <img src="./Picture1.png" alt="Picture 1">
</p>

**Description:** Microsoft Azure hẳn là khái niệm vẫn khá khá xa lạ với chúng ta, thế nhưng đối với những người am hiểu trong lĩnh vực công nghệ, những gi mà Azure mang lại thì vô cùng tuyệt vời. Thế Azure là gì và chúng ta có thể khai thác gì từ nó? Hãy cùng nhau tìm hiểu.
## Azure là gì?
Microsoft Azure là một nền tảng điện toán đám mây được phát hành bởi đại gia công nghệ Microsoft cung cấp từ ngày 1 tháng 1 năm 2010. Nền tảng này mang đến một phạm vi lớn các ứng dụng và dịch vụ trực tuyến có thể sử dụng từ cả môi trường tại nhà lẫn trên internet. Gía cả sẽ tính dựa trên sự tiêu thụ tài nguyên của người dùng (Bao gồm CPU, băng thông, lưu trữ, giao dịch). 
Điện toán đám mây (Cloud Computing) là thuật ngữ chỉ việc thực hiện lưu trữ và truy cập các dữ liệu được lưu trữ đó trên internet thay vì thực hiện trên các thiết bị nhớ như USB, ổ cứng, thẻ nhớ. 4 loại mô hình triển khai điện toán đám mây đang được sử dụng phổ biến là: Public Cloud, Private Cloud, Hybrid Cloud và Community Cloud. Trong đó, hai mô hình được người dùng ưa chuộng là:
-	Public Cloud: tất cả người dùng sẽ dùng chung tài nguyên. Nhà cung cấp dịch vụ sẽ trực tiếp quản lý và bảo vệ dữ liệu trên đám mây.
-	Private Cloud: dịch vụ điện toán đám mây riêng thường được cung cấp cho các doanh nghiệp để đảm bảo an toàn dữ liệu. Private cloud sẽ được bảo vệ bên trong tường lửa của công ty và doanh nghiệp trực tiếp quản lý.
Microsoft Azure là điển hình của 1 loại Public Cloud, tất cả phần cứng, phần mềm, công cụ hỗ trợ đều thuộc sở hữu của cloud provider và có thể chia sẻ với người khác nếu họ chi trả đúng giá thành sử dụng.

## Mô hình quản lý dữ liệu trong Microsoft Windows Azure
Tương tự như những công cụ cloud khác, Microsoft Azure gồm 3 cấu trúc cơ bản IAAS - PAAS – SAAS:

<figure align="center">
  <img src="./Picture2.png" alt="Alt text">
  <figcaption>Figure 1: Cấu trúc quản lý dữ liệu trong Microsoft Windows Azure.</figcaption>
</figure>

IaaS là viết tắt bởi Infrastructure as a Service. Nó được coi là Host (chủ nhà), cung cấp Remote Desktop, Virtual machine và Sever. Với 1 máy ảo Azure sẽ quản lý tất cả các lý tự, các hệ điều hành của thiết bị bạn đang chạy.

PaaS là viết tắt của Platform-as-a-Service và có công dụng là Bulid (xây dựng). Với dịch vụ đám mây, Azure giúp xử lý tất cả các hệ điều hành để bạn chỉ tập trung vào những gì quan trọng nhất. Nó xây dựng một ứng dụng chất lượng cho người dùng. Trong PaaS thì Azure Website được coi là phương pháp đơn giản nhất, rẻ nhất và nhanh nhất cho việc đưa ứng dụng của bạn lên đám mây.

SaaS là viết tắt cho Software As A Service hay còn được gọi là Consume (tiêu thụ). Nó cho phép người dùng truy cập các ứng dụng trực tuyến được gửi qua internet và web mà không cần lo lắng về việc cài đặt.

## Các dịch vụ được cung cấp bởi Azure
<figure align="center">
  <img src="./Picture3.png" alt="Alt text">
  <figcaption>Figure 2: Bản tóm tắt các dịch vụ Azure đem đến cho khách hàng.</figcaption>
</figure>

Azure cung cấp các dịch vụ đầy đủ trong mọi lĩnh vực. Từ DevOps đến phân tích kinh doanh cho đến Internet of Things, bạn có thể bắt đầu xây dựng và triển khai mở rộng hiệu quả nhất với nguồn ngân sách của bạn. Lưu trữ trên Azure sẽ giúp bạn dễ dàng truy cập được dữ liệu từ nhiều nguồn, từ nhiều thiết bị khác nhau ở mọi nơi, đảm bảo tính an toàn dữ liệu. Bạn có thể xem hình và tham khảo tại để biết cụ thể thông tin các loại dịch vụ họ cung cấp:

https://azure.microsoft.com/

## Làm thế nào để tạo server và database trên Microsoft Azure?
Mình sẽ hướng dẫn bạn cách TẠO 1 SQL DATABASE trên Microsoft Azure. Bạn truy cập vào đường link:

http://azure.microsoft.com/en-us/

Đăng nhập vào MS Azure của bạn (Nếu bạn chưa có thì nhấp create an account nhé):

<figure align="center">
  <img src="./Picture4.png" alt="Alt text">
  <figcaption>Figure 3: Trang đăng nhập.</figcaption>
</figure>

Kích chọn SQL Database

<figure align="center">
  <img src="./Picture5.png" alt="Alt text">
  <figcaption>Figure 4: Cửa sổ SQL Database..</figcaption>
</figure>

Click vào “Server: Configure required settings” 🡪 Create a new server. Nhớ điền thông tin vào các trường đánh dấu * đỏ nhé rồi nhấn Select. Sau đó, chọn cấu hình SQL Database. Tùy theo giá tiền chi trả, Database của bạn sẽ có tốc độ truy cập khác nhau, mặc định sẽ là S2 Standard.

<figure align="center">
  <img src="./Picture6.png" alt="Alt text">
  <figcaption>Figure 5: Bảng đăng ký dịch vụ.</figcaption>
</figure>

Tới đây thì cơ bản đã hoàn thành bước tạo SQL Database trên Microsoft Azure. Bạn sẽ thấy screen như dưới đây nếu tạo lập thành công:

<figure align="center">
  <img src="./Picture7.png" alt="Alt text">
  <figcaption>Figure 6: Kết quả đăng ký.</figcaption>
</figure>

Do bài viết có hạn, mình chỉ hướng dẫn bạn cách tạo database. Bạn còn 1 bước quan trọng nữa là phải White-list IP Client để connect lên SQL Database từ máy của bạn được hướng dẫn ở đường link sau:

https://doc.sitecore.com/developers/managed-cloud/en/ip-whitelisting-for-azure-sql-server-and-web-apps.html.

<figure align="center">
  <img src="./Picture8.png" alt="Alt text">
  <figcaption>Figure 7: Your image caption goes here.</figcaption>
</figure>

## Azure DevOps là gì?

Nói đến Azure thì không thể bỏ sót Azure DevOps, đây là kho lưu trữ mã riêng miễn phí không giới hạn; cho phép theo dõi lỗi, hạng mục công việc, thông tin phản hồi... Các nhà phát triển có thể làm việc trên đám mây bằng cách sử dụng Azure DevOps Service hoặc làm việc tại on-premise bằng cách sử dụng Azure DevOps Server – trước đây còn có tên gọi là Visual Studio Team Foundation Server (TFS).

### Các dịch vụ của Azure DevOps
Mình xin giới thiệu một số bộ tính năng tích hợp của Azure DevOps mà bạn có thể truy cập thông qua trình duyệt web hoặc ứng dụng IDE như:
-	Azure Repos: cung cấp kho kiểm soát phần mềm Git hoặc Team Foundation Version Control (TFVC) để kiểm soát nguồn mã của bạn.
-	Azure Pipelines: cung cấp dịch vụ xây dựng và phát hành để hỗ trợ khả năng tích hợp và chuyển giao liên tục (CI/CD).
-	Azure Boards: cung cấp một bộ công cụ Agile để hỗ trợ lập kế hoạch và theo dõi công việc bằng phương pháp Kanban và Scrum.
-	Azure Test Plans: cung cấp một số công cụ để kiểm tra ứng dụng của bạn, bao gồm: kiểm tra thủ công và kiểm tra liên tục.
-	Azure Artifacts: cho phép chia sẻ các gói Maven, npm và NuGet từ các nguồn công khai và cá nhân.
-	Các công cụ cộng tác bao gồm các dashboard có thể tùy chỉnh với các tiện ích có thể định cấu hình để chia sẻ thông tin, tiến trình và xu hướng, thông báo cấu hình...

### Bạn nên lựa chọn DevOps Azure nào?
#### Azure DevOps Service
Hãy lựa chọn Azure DevOps Service nếu bạn muốn thu được những kết quả sau:
-	Cài đặt nhanh
-	Hoạt động không cần bảo trì
-	Cộng tác dễ dàng giữa các tên miền
-	Mức độ mở rộng đàn hồi
-	Bảo mật vững chắc
Các dịch vụ được cung cấp:
●	Azure Boards: lập kế hoạch, theo dõi và thảo luận công việc với các thành viên trong nhóm của bạn.
●	Azure Pipelines: Liên tục xây dựng, kiểm tra và triển khai đối với bất kỳ nền tảng hay đám mây nào.
●	Azure Repos: nhận repos Git riêng không giới hạn và được lưu trữ trên đám mây cho dự án của bạn.

#### Azure DevOps Server
Hãy lựa chọn Azure DevOps Server nếu bạn muốn thu được những kết quả sau:
-	Dữ liệu của bạn chỉ thuộc trong mạng của bạn.
-	Các yêu cầu tùy chỉnh theo dõi công việc của bạn được đáp ứng tốt hơn với mô hình quy trình XML On-premise – mô hình hỗ trợ sửa đổi các tệp với định dạng XML – so với các yêu cầu được cung cấp với mô hình quy trình Kế thừa (Inheritance).

Hãy bắt đầu miễn phí bằng cách tải xuống Azure DevOps Server Express. Sau đó bạn hãy tải code lên để chia sẻ hoặc kiểm soát nguồn. Bắt đầu theo dõi công việc của bạn bằng Scrum, Kanban hoặc kết hợp với các phương pháp khác.

## Azure developer là gì?
Nói đơn giản, dễ hiểu thì những Developer xây dựng và phát triển ứng dụng, test và deploy chúng bằng cách sử dụng dịch vụ và những công cụ mạnh mẽ của Azure được gọi là những Azure developer.
Lý do nào để bạn trở thành 1 Azure developer nhỉ? Nhiều lắm nhé, nghe mình kể đây:
-	Sự phổ biến của Microsoft Azure trong những doanh nghiệp lớn làm cho nó trở thành một nền tảng lý tưởng cho các chuyên gia công nghệ hiểu biết để làm chủ. Theo MarketWatch: Microsoft Azure đang phát triển với tốc độ chóng mặt 120.000 khách hàng mới mỗi tháng.
-	Azure quen thuộc với Windows, dễ mở rộng, giá cả hiệu quả và khả năng tương tác thân thiện lai khiến nó trở thành lựa chọn hấp dẫn cho nhiều doanh nghiệp, do đó nhu cầu cho các nhà phát triển Azure là rất sáng sủa và hấp dẫn.
-	Bên cạnh đó, ngay cả khi bạn đã làm việc như một nhà phát triển cho doanh nghiệp, việc thành thạo với Azure sẽ nâng cao giá trị và thị trường của bạn. Bạn chỉ cần trau dồi các kỹ năng phù hợp

### Cần những gì để trở thành một Azure developer?
Bạn cần có 1 vốn kiến thức về cloud và một số bộ kỹ năng tiên quyết đặc thù để đáp ứng công việc của 1 một Azure developer. Đối với 1 starter thì có 3 bộ kỹ năng căn bản phải có là:
-	Thứ nhất, có hiểu biết và làm việc được với các sản phẩm của MS như Powershell, Office 365 vì những công cụ này thường tích hợp với Azure.
-	Thứ hai, có kinh nghiệm về lập trình các ngôn ngữ JavaScript, SQL Server và HTML5. Đây như là điều bắt buộc với những người có ý định phát triển ứng dụng trên Azure.
-	Thứ ba, như mình đã nói, từng có kinh nghiệm về AWS hay Google Cloud sẽ là 1 lợi thế cho bạn vì bạn đã hiểu nguyên lý hoạt động của databases, servers, networks và cách làm việc trong môi trường cloud.

### Trở thành nhà phát triển với chứng chỉ Azure Developer Associate

	Thế, làm sao để bạn có được những kiến thức này? Kiến thức vô cùng rộng lớn và để biết mình nên đi đâu hay có “trôi lạc” giữa đại dương mênh mông đó không, mình sẽ chia sẻ cho bạn một lộ trình và hết lộ trình này là một bản chứng nhận, xác nhận bạn đã sẵn sàng để làm việc. Lộ trình đó là cuộc thi lấy chứng chỉ Azure Developer Associate.

![Picture9.png](Picture9.png)

Theo kinh nghiệm của chị Trần Thị Phương Thảo, một thí sinh đã thi đậu chứng chỉ Microsoft Certified Azure Developer Associate vào tháng 6 năm 2019 chia sẻ: Thời gian thi là 3 tiếng gồm tổng cộng 51 câu hỏi. Đầu tiên là 31 câu hỏi về những lý thuyết chung chung. Sau đó là 3,4 case studies. Mỗi case study gồm khoảng 4-6 câu hỏi để giải quyết tình huống cho bài toán đó. Kế hoạch luyện thi được chị chia thành 3 tuần với những nội dung như sau
Tuần 1 - đọc tài liệu cơ bản trên trang của Microsoft: https://docs.microsoft.com/en-us/learn/paths/azure-fundamentals/ và pluralsight: https://www.pluralsight.com/paths/developing-solutions-for-microsoft-azure-az-203, khi xong mỗi chương có quiz để kiểm tra lại và có điểm cho mỗi phần đã hoàn thành.

Tuần 2 - xem video của khoá AZ-203 Developing Solutions for Microsoft Azure Exam Prep trên Udemy của Scott Duffy. Chị chia sẻ thấy ai thi môn này đều ôn cái này hết.

Tuần 3 - review lại kiến thức bằng cách vào Repo Azure Study Groups AZ-203 trên trang GitHub của Jazzy Wagdaddy. Trong hoàn cảnh bể tài liệu rộng miên man, lung tung cả lên thì bài giảng ở đây là 1 công cụ tiện lợi với bạn.

Chỉ 3 tuần luyện tập chăm chỉ là chị đã thi đậu rồi đấy. Về phần bạn, bạn sẽ trở thành một Azure Developer kế tiếp chứ?

# Kết luận
Bài viết này đem đến cho các bạn cái nhìn tổng quan về Microsoft Azure và Azure DevOps, đồng thời cung cấp cho bạn 1 lộ trình học để trở thành 1 Azure developer chuyên nghiệp. Hy vọng các bạn tìm thấy được những điều bổ ích từ bài viết và chúc các bạn thành công trên con đường lập nghiệp với Azure.

Tham khảo:
https://quantrimang.com/microsoft-windows-azure-kham-pha-he-dieu-hanh-dam-may-51203.
https://docs.microsoft.com/en-us/azure/guides/developer/azure-developer-guide.
https://www.simplilearn.com/how-to-become-an-azure-developer-article.
