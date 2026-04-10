# Báo cáo phân tích biến thể các vùng NS1, VP1, VP2

## Phân tích biến thể vùng NS1

### Dữ liệu

Dữ liệu đầu vào được sử dụng là các protein NS1 thu được từ các hệ gene của **Parvovirus B19** trên cơ sở dữ liệu NCBI GenBank và sau khi chú giải bằng **Prokka**.

|ID|Tên chủng|Vị trí vùng NS1 (bp)|Độ dài (bp)|
|----|----|----|-----|
|AF162273|HV|615-2630|2016|
|M13178|Pvbaua|436-2451|2016|
|AB030694|RM|372-2387|2016|
|AF113323|AF113323|12-2027|2016|
|AY083235|CDC105|1-515|515|
|AY083236|CDC106|1-515|515|
|AY661660|AY661660|1-551|515|
|AY661661|AY661661|1-551|515|
|DQ357064|DQ357064|41-2056|2016|
|DQ357065|DQ357065|7-2022|2016|
|AJ249431|R225|2-568|567|
|AY044266|Lali|408-2423|2016|
|AY083239|E99.3|1-515|515|
|AY083240|E99.4|1-515|515|
|AY661663|AY661663|1-551|551|
|AY661664|AY661664|1-551|551|
|AY661665|AY661665|1-551|551|
|AX003421|V9|328-2343|2016|
|AY083234|D91.1|323-2338|2016|
|AY083237|A95.1|1-515|515|
|AY083238|E99.2|1-515|515|
|AY083241|E00.2|1-515|515|
|AY083242|E01.1|1-515|515|
|121|121|87-1250|1164|
|182|182|87-1250|1164|
|184|184|42-1250|1209|
|211|211|87-1250|1164|

### Phương pháp

Các trình tự protein NS1 của những trình tự tham chiếu được thu thập ở cơ sở dữ liệu genbank (NCBI). Đồng thời, dữ liệu giải trình tự Sanger (121, 182, 184, 211) được chú giải bằng công cụ **Prokka** nhằm xác định vị trí và trình tự protein NS1.

Các trình tự protein được tổng hợp và thực hiện dóng hàng bằng công cụ **ClustalW**. Sau đó, độ tin cậy của việc dóng hàng được kiểm tra bổ sung bằng cách sử dụng chương trình **BioEdit**.

Các biến thể được phát hiện ở 4 trình tự Sanger được thống kê ở **Bảng thống kê** phần **Kết quả**

### Kết quả

Các biến thể chỉ được xác định dựa vào vùng dóng hàng của 4 mẫu Sanger với hệ gene tham chiếu và chỉ có các vị trí dẫn đến biến đổi acid amin.

Bảng thống kê:

|Vùng gene|Vị trí base|Số lượng đột biến|Tỷ lệ đột biến|Base tham chiếu|Base đột biến|Loại đột biến|Đột biến acid amin|121|182|184|211|
|---------|-----------|-----------------|--------------|---------------|-------------|-------------|------------------|---|---|---|---|
|NS1|2275|2|2/4|T|C|missense|F554S|1|0|0|1|
|NS1|2286|3|3/4|T|C|missense|S558P|1|1|0|1|
|NS1|2302|1|1/4|T|C|missense|V563A|0|0|1|0|

## Phân tích biến thể vùng VP1

4 mẫu Sanger đều không phát hiện các vùng protein VP1 nên phần phân tích này sẽ không tiến hành.

## Phân tích biến thể vùng VP2

4 mẫu Sanger đều không phát hiện các vùng protein VP2 nên phần phân tích này sẽ không tiến hành.
