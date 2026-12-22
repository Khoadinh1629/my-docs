# React Native – Ngôn ngữ tương lai của các nền tảng di động
*Description:* Bạn đang khát khao trở thành một lập trình viên di động thực thụ có thể xây dựng những ứng dụng cuốn hút hàng triệu lượt trải nghiệm? Bạn đang phân vân không biết nên lựa chọn công cụ nào làm hành trang cho mình trên con đường đó? Theo thời gian, bạn lo lắng rằng trong tương lai công cụ đó liệu có còn phổ biến ở lĩnh vực mà bạn đang dốc sức đầu tư? React Native là câu trả lời cho bạn ngay bây giờ, trong tương lai.

<div align="center">

  ![Picture 1](./Picture1.png)

</div>

## React Native là gì?
React Native là một framework mã nguồn mở dùng để xây dựng các ứng dụng di động sử dụng javascript do Facebook phát hành. Framework này có cấu trúc thiết kế giống như React - các giao diện, chức năng được cấu thành từ các thành phần con (component). Được sử dụng để phát triển nhiều ứng dụng di động khác nhau như Android, iOS, Web, UWP.

### Sự khác biệt của Native và Hybrid
<div align="center">

  ![Picture 2](./Picture2.png) 

</div>

Hybrid apps có thể được xây dựng cho bất kỳ nền tảng nào từ một code base duy nhất, nên chúng rẻ hơn nhiều so với native apps. Việc xây dựng một hybrid app cũng thường nhanh hơn một native app, các hybrid apps sử dụng chung một code base duy nhất để chạy trên nhiều nền tảng. Từ đó nó cũng rút ngắn đáng kể thời gian ra mắt thị trường.
Tuy nhiên Hybrid apps chỉ là lựa chọn hợp lý để phát triển các sản phẩm có ngân sách và thời gian phát triển hạn hẹp. Đối với những dự án lớn với thời gian lâu dài, đòi hỏi hiệu năng cao để tăng trải nghiệm khách hàng thì hiệu năng của Hybrid apps sẽ bị giảm và không tương tác được hết các tài nguyên hệ thống phần mềm và phần cứng. Khi phân tích performance của Hybrid so với Native, rõ ràng các Native app sẽ nhanh hơn do chúng được xây dựng với framework có nguồn gốc từ platform. Ngoài ra, chúng có thể hoạt động ở chế độ ngoại tuyến, đây vẫn là một vấn đề đối với các ứng dụng xây dựng bởi Hybrid app, mà bạn biết đâu phải lúc nào người dùng cũng đến nơi có mạng internet. Vì những lý do này mà React Native thường là lựa chọn số 1 trong mắt các công ty lớn.

### Những phiên bản của React Native
Bản đầu tiên là 0.5 được Facebook công bố ngày 26 tháng 3 năm 2015. Kể từ đó, React Native luôn được phát triển thường xuyên. Bản 0.61.5 phát hành ngày 23 tháng 11, 2019 được xem như là bản ổn định nhất. Facebook cho biết sẽ cho ra mắt người dùng phiên bản mới nhất 0.62 vào thời gian tới. Bạn có thể tham khảo thông tin cập nhật tại:

https://reactjs.org/versions/.

## Học React Native cần gì?
### Biết cách thức mà React Native hoạt động:

<div align="center">

  ![Picture 3](./Picture3.png) 

  *Hình vẽ mô tả cho hoạt động của React.*

</div>

Để hiểu về nền tảng kỹ thuật của React Native, chúng ta cần tìm hiểu một trong những tính năng của React đó là Virtual DOM. Virtual DOM hoạt động như một layer nằm giữa, mô tả về cách hiển thị mọi thứ và công việc được thực hiện để show trên page. Để hiển thị UI trên browser, developer phải sửa DOM (Document Object Model) của browser. Đây là cách tốn hiệu năng vì viết lại DOM nhiều lần sẽ tác động đáng kể đến performance. Dưới đây là cách mà React Native hoạt động. Thay vì render DOM của browser, Reat Native gọi Objective-C API để hiển thị lên iOS component, hoặc Java API để hiển thị lên Android component. Bridge là cầu nối giữa các React Component với native UI element tương ứng ví dụ như View có thể là iOS UIView.

<div align="center">

  ![Picture 4"](./Picture4.png) 

</div>

Khái niệm quan trọng tiếp theo cần biết là Rendering Lifecycle. Đối với React, khi chạy trong browser, vòng đời của nó bắt đầu khi mounting các React Component.

<div align="center">

  ![Picture 5](./Picture5.png) 

</div>

Sau đó React xử lý việc rendering và rerendering các component cần thiết.
<div align="center">

  ![Picture 6](./Picture6.png) 

</div>

Đối với trạng thái render, dev trả về HTML markup từ method render của React component mà React sau đó hiển thị trực tiếp vào page khi cần thiết
Vòng đời của React Native thì cũng tương tự như vậy, nhưng quá trình render hơi khác ở chỗ Bridge là Bridge biên dịch các mã JS và gọi platform của host, các API và các UI elements. Vì React Native không chạy trên main thread, nó có thể chạy bất đồng bộ nên nó không ảnh hưởng đến trải nghiệm của người dùng.

### Một vốn liếng JavaScript vừa đủ
Bạn chỉ cần tập trung vào một tập hợp các kỹ thuật nâng cao của Javascript là ES6 (ECMAScript 6) để có thể lập trình React Native. Nội dung về ES6 có thể tóm lược như sau:
-	Điều kiện bắt buộc: hiểu biết kiến thức căn bản về javascript và nhớ cài đặt Browser phiên bản 2015 về sau.
-	Nội dung chủ yếu: Biến, cấu trúc điều khiển, cấu trúc lặp; Array; Đọc, ghi chuỗi JSON.
Công cụ học tập dành cho bạn: 
-	Series video tự học ES6 - ECMAScript 6 miễn phí.
-	Series ES6 & TypeScript căn bản của TEDU Channel.

### Cài đặt được React Native
React Native có thể chạy trên Windows, Linux, MacOS. Do bài viết có hạn, sau đây mình chỉ trình bày cho bạn cách cài và sử dụng react native trên Linux, cụ thể là Ubuntu phiên bản 18.04 (Những cách cách cài đặt khác bạn có thể xem trên trang hướng dẫn của Facebook. Nếu cũng bạn chỉ muốn trải nghiệm về cách lập trình thì sử dụng online editor EXPO, cách cài đặt cũng rất đơn giản thôi).

Mở Ubuntu và các bạn cài đặt theo trình tự sau nhé (copy thẳng vào terminal thôi):

1.	Cài đặt node và npm
Cài NVM:

```bash
apt-get update
apt-get install build-essential libssl-dev

# install nvm
curl -o- https://raw.githubusercontent.com/creationix/nvm/v0.33.8/install.sh | bash

# reload bash
source ~/.bashrc

# kiểm tra lại version
nvm --version

```

Cài Node:
```bash
// install latest node
nvm install node

// set default node version for nvm
nvm alias default node

// check version of node and npm
node -v
npm -v

```

2.	Cài watchman
```bash
git clone https://github.com/facebook/watchman.git
cd watchman/
git checkout v4.9.0
sudo apt-get install -y autoconf automake build-essential python-dev libssl-dev libtool
./autogen.sh
./configure
make
sudo make install

```
3.	Cài đặt android studio
Cài đặt Java (cái này là bắt buộc nhé).
```bash
sudo apt install openjdk-8-jre openjdk-8-jdk

```

Cài android studio:
```bash
sudo snap install android-studio

```

Bạn cần config lại path theo phần dưới đây vào file `.bash_profile` hoặc `.zshrc`:
```bash
export ANDROID_HOME=$HOME/Android/Sdk
export PATH=$PATH:$ANDROID_HOME/tools
export PATH=$PATH:$ANDROID_HOME/tools/bin
export PATH=$PATH:$ANDROID_HOME/platform-tools
# Config khi bật máy ảo bằng terminal dùng alias nhanh hơn là việc gõ đường dẫn :v
function emulator { ( cd "$(dirname "$(whence -p emulator)")" && ./emulator "$@"; ) }
alias emu="$ANDROID_HOME/tools/emulator"

```
Reload .bash_profile hoặc .zshrc:
```bash
source ~/.bash_profile

```

Cách tạo và bật máy ảo:
```bash
// Create avd device
avdmanager create avd -n doo1 -k "system-images;android-27;google_apis_playstore;x86" --device 'Nexus 5X
// run emulator
emu -avd doo1

```

<div align="center">

  ![Picture 7](./Picture7.png) 

</div>

4. Cài đặt react-native

Lằng nhằng thế thôi, vào vấn đề chính này:
```bash
npm install -g react-native-cli

```

Tạo và build một app nào:

```bash
react-native init AwesomeApp
// Move to created project dir.
cd AwesomeApp
// Start react-native packager
npm start
// open up another terminal and run android
react-native run-android

```

### Các Bước để run app
1.	Bật emulator
`emu @Pixel_API_23` => tương ứng với cái alias ở trên kia nhé!  Trong terminal trỏ đến thư mục của app rồi chạy lệnh `yarn start`.
2.	Build app
Giữ nguyên tab terminal tab trên nhé, mở tab mới cũng trỏ đên thư mục đó và chạy lệnh sau để build app `react-native run-android`. Việc còn lại là thưởng thức thành quả lao động tương tự như bạn thấy đây.

<div align="center">

  ![Picture 8](./Picture8.png) 

</div>

## Học React Native căn bản
Các bạn fresher thường lo lắng rằng tự học React native có khó không? Tất nhiên sẽ không dễ vì khi bắt đầu bất cứ một thứ gì mới mẻ, bạn sẽ đều cảm thấy khó khăn. Nhưng yên tâm đi, với Reactive, nếu có lộ trình học đúng đắn cùng với tài liệu chất lượng và sự cần cù, chăm chỉ, chắc chắn bạn sẽ chẳng những không thấy khó mà thay vào đó là cảm giác cực kỳ đơn giản, dễ tiếp thu.

### Các nguồn tài nguyên tham khảo
Các tài liệu, giáo trình:
-	Bộ tài liệu lập trình với [React native trọn bộ](https://www.fshare.vn/folder/7L27JWN94GML?token=1585447332) gồm 20 bài giảng kèm bài tập từ cơ bản đến nâng cao sẽ giúp các bạn nắm bắt được toàn bộ kiến thức về React Native thông qua các ứng dụng thực tiễn, tiết kiệm thời gian tìm kiếm.
Các khóa học:
-	[Khóa học sưu tầm trên Tpi Khoa phpm](https://drive.google.com/file/d/1u2KabAsIrGdsIqzt0mrcE6nX3svaTDVj/view). (pass giải nén mặc định: fshare.org)
-	[Khóa học Coursera - Welcome to Front-End Web Development with React](https://www.coursera.org/lecture/front-end-react/welcome-to-front-end-web-development-with-react-zHA5u).
Các forum của cộng đồng người dùng React Native: GitHub, stackoverflow, nativebase.io

### Lộ trình học phù hợp nhất
Nhìn chung các khóa học và tài liệu đều bao gồm những nội dung theo trình tự sau:

<div align="center">

  ![Picture 9](./Picture9.png) 
  
</div>

-	Java Script (ES6): Như mình đã nói phần trước, đây là bước tiên quyết.
-	Tìm hiểu các Component: Đây là phần quan trọng nhất của cả lộ trình, bạn sẽ phải học và hiểu thật kỹ cách dùng các Component cơ sở như: Text, View, Image... Component lẫn Advanced Component như: Tạo Mennu slider, Tabbar và cách truyền tham số giữa chúng.
-	Thiết kế giao diện: Bạn sẽ tìm hiểu về style và cách tạo dựng giao diện.
-	Xây dựng dịch vụ với Web API với NodeJS: cách làm việc với tập tin JSON, xử lý đồng bộ, trao đổi dữ liệu.
-	Khi đã tiếp thu hết lý thuyết thì việc còn lại là phải thực hành để kiểm chứng độ lĩnh hội của bạn chứ nhỉ.

## Có nên học React Native không?
React Native đã và đang là xu thế và có tốc độ phát triển chóng mặt. Bản thân cha đẻ của React Native là Facebook cũng coi đây là một dự án trọng điểm và sử dụng nó để phát triển nhiều dự án quan trọng như Marketplace, Blood Donations, Crisis Response, Privacy Shortcuts và cả ứng dụng di động dành cho Tai nghe Oculus Go VR.
Với hơn 2500 commits chỉ trong năm 2018 từ hơn 500 cộng tác viên, cộng đồng React Native đang phát triển lớn mạnh hơn bao giờ hết. Những trang chủ, diễn đàn như GitHub, stackoverflow, mình đã giới thiệu luôn chiếm 1 phần đông những nhà lập trình React Native chuyên nghiệp hỗ trợ bạn bất cứ khi nào.

Công nghệ mới đồng nghĩa với việc khó tuyển người, và lập trình viên React Native sẽ “có giá” hơn so với các vị trí khác. Thông thường, các vị trí dành cho React Native chỉ yêu cầu trung bình 6 tháng kinh nghiệm lập trình cho vị trí junior (so với việc yêu cầu khoảng 1 năm kinh nghiệm), thậm chí chấp nhận đào tạo lại do khát nhân lực. Ngoài ra mức lương khởi điểm cho React Native Developer trung bình cao hơn so với các vị trí khác từ 10% - 30%.

Cơ hội nghề nghiệp sáng láng, lộ trình học sẵn có, tài liệu chất lượng, bạn còn chờ đợi gì nữa mà bạn không bắt đầu sự nghiệp của mình với React Native? Thời gian đang trôi đi và nếu không xuất phát từ hôm nay, lợi thế “người tiên phong” của các bạn sẽ mất rất nhanh vào tay những người trẻ tuổi hơn biết chớp thời cơ đấy.

Nguồn tham khảo:

https://techmaster.vn/posts/35099/tong-quan-ve-react-native.

https://mindx.edu.vn/blog/post/nen-hoc-react-native-ngay-neu-la-lap-trinh-vien-di-dong.

https://viblo.asia/p/react-native-hoat-dong-nhu-the-nao-aWj53OO856m.

https://techmaster.vn/posts/35099/tong-quan-ve-react-native.
