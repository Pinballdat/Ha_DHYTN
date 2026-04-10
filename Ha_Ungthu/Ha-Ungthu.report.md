# Báo cáo phân tích biến thể các vùng NS1, VP1, VP2 (Ung thư)

## Phân tích biến thể vùng NS1

### Dữ liệu

Dữ liệu đầu vào được sử dụng là các protein NS1 thu được từ các hệ gene của **Parvovirus B19** trên cơ sở dữ liệu NCBI GenBank và sau khi chú giải bằng **Prokka**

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
|HCC13|HCC13|87-1250|1164|
|HCC37|HCC37|87-1250|1164|
|HCC82|HCC82|87-1250|1164|

### Phương pháp

Các trình tự protein NS1 của những trình tự tham chiếu được thu thập ở cơ sở dữ liệu genbank (NCBI). Đồng thời, dữ liệu giải trình tự Sanger (HCC13, HCC37, HCC82) được chú giải bằng công cụ **Prokka** nhằm xác định vị trí và trình tự protein NS1.

Các trình tự protein được tổng hợp và thực hiện dóng hàng bằng công cụ **ClustalW**. Sau đó, độ tin cậy của việc dóng hàng được kiểm tra bổ sung bằng cách sử dụng chương trình **BioEdit**.

Các biến thể được phát hiện ở 3 trình tự Sanger được thống kê ở **Bảng thống kê** phần **Kết quả**

### Kết quả

Các biến thể chỉ được xác định dựa vào vùng dóng hàng của 3 mẫu Sanger với hệ gene tham chiếu và chỉ có các vị trí dẫn đến biến đổi acid amin.

Bảng thống kê:

|Vùng gene|Vị trí base|Số lượng đột biến|Tỷ lệ đột biến|Base tham chiếu|Base đột biến|Loại đột biến|Đột biến acid amin|HCC13|HCC37|HCC82|
|---------|-----------|-----------------|--------------|---------------|-------------|-------------|------------------|-----|-----|------|
|NS1|2040|2|2/3|G|A|missense|E476K|0|1|1|
|NS1|2275|3|3/3|T|C|missense|F554S|1|1|1|
|NS1|2286|3|3/3|T|C|missense|S558P|1|1|1|
|VP1|2710|1|1/1|G|C|missense|V30L|1|-|-|
|VP1|2812|1|1/1|G|A|missense|A64T|1|-|-|
|VP1|2915|1|1/1|G|A|missense|S98N|1|-|-|
|VP1|3380|1|1/1|G|T|missense|S253I|1|-|-|
|VP1|3425|1|1/1|C|G|missense|S268C|1|-|-|
|VP1|3457|1|1/1|C|G|missense|H279A|1|-|-|
|VP1|3458|1|1/1|A|C|missense|H279A|1|-|-|

## Phân tích biến thể vùng VP1

### Dữ liệu

Dữ liệu đầu vào được sử dụng là các protein VP1 thu được từ các hệ gene tham chiếu của B19 trên NCBI và của 1 mẫu Sanger từ công cụ **Prokka**.

|ID|Tên chủng|Vị trí vùng VP1 (bp)|Độ dài (bp)|
|----|----|----|-----|
|AF162273|HV|2623-4968|2346|
|M13178|Pvbaua|2444-4789|2346|
|AB030694|RM|2380-4725|2346|
|AF113323|AF113323|2020-4365|2346|
|AY083235|CDC105|508-994|487|
|AY083236|CDC106|508-994|487|
|AY661660|AY661660|544-2808|2265|
|AY661661|AY661661|544-2808|2265|
|DQ357064|DQ357064|2049-4394|2346|
|DQ357065|DQ357065|2015-4360|2346|
|AJ249431|R225|561-1067|507|
|AY044266|Lali|2416-4761|2346|
|AY044268|HaAm|311-2630|2320|
|AY083239|E99.3|508-994|487|
|AY083240|E99.4|508-994|487|
|AY661663|AY661663|544-2889|2346|
|AY661664|AY661664|544-2889|2346|
|AY661665|AY661665|544-2889|2346|
|AX003421|V9|2336-4681|2346|
|AY083234|D91.1|2331-4676|2346|
|AY083237|A95.1|508-994|487|
|AY083238|E99.2|508-994|487|
|AY083241|E00.2|508-994|487|
|AY083242|E01.1|508-994|487|
|HCC13|HBV140|1243-2163|921|

### Phương pháp

Các trình tự protein VP1 của những trình tự tham chiếu được thu thập ở cơ sở dữ liệu genbank (NCBI). Đồng thời, dữ liệu giải trình tự Sanger (HCC13) được chú giải bằng công cụ **Prokka** để xác định trình tự protein VP1. Các trình tự còn lại không phát hiện protein VP1.

Các trình tự protein được tổng hợp và thực hiện dóng hàng bằng công cụ **ClustalW**. Sau đó, độ tin cậy của việc dóng hàng được kiểm tra bổ sung bằng cách sử dụng chương trình **BioEdit**.

Bảng thống kê biến thể protein được tóm tắt ở phần **Kết quả**.

### Kết quả

Các biến thể chỉ được xác định dựa vào vùng dóng hàng của 1 mẫu Sanger với hệ gene tham chiếu và chỉ có các vị trí dẫn đến biến đổi acid amin.

Bảng thống kê:

|Vùng gene|Vị trí base|Số lượng đột biến|Tỷ lệ đột biến|Base tham chiếu|Base đột biến|Loại đột biến|Đột biến acid amin|HCC13|HCC37|HCC82|
|---------|-----------|-----------------|--------------|---------------|-------------|-------------|------------------|-----|-----|------|
|NS1|2040|2|2/3|G|A|missense|E476K|0|1|1|
|NS1|2275|3|3/3|T|C|missense|F554S|1|1|1|
|NS1|2286|3|3/3|T|C|missense|S558P|1|1|1|
|VP1|2710|1|1/1|G|C|missense|V30L|1|-|-|
|VP1|2812|1|1/1|G|A|missense|A64T|1|-|-|
|VP1|2915|1|1/1|G|A|missense|S98N|1|-|-|
|VP1|3380|1|1/1|G|T|missense|S253I|1|-|-|
|VP1|3425|1|1/1|C|G|missense|S268C|1|-|-|
|VP1|3457|1|1/1|C|G|missense|H279A|1|-|-|
|VP1|3458|1|1/1|A|C|missense|H279A|1|-|-|

## Phân tích biến thể vùng VP2

3 mẫu Sanger đều không phát hiện các vùng protein VP2 nên phần phân tích này sẽ không tiến hành.
