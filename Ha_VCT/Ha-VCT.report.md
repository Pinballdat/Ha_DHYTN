# Báo cáo phân tích biến thể các vùng NS1, VP1, VP2 (Viêm cơ tim)

## Phân tích biến thể vùng NS1

### Dữ liệu vùng NS1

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
|VCT07|VCT07|87-1250|1164|
|VCT34|VCT34|87-1250|1164|
|VCT40|VCT40|87-1250|1164|
|VCT65|VCT65|87-1250|1164|
|VCT75|VCT75|87-1250|1164|
|VCT87|VCT87|87-1250|1164|
|VCT94|VCT94|87-1250|1164|
|VCT107|VCT107|87-1250|1164|
|VCT110|VCT110|87-1250|1164|

### Phương pháp phân tích biến thể vùng NS1

Các trình tự protein NS1 của những trình tự tham chiếu được thu thập ở cơ sở dữ liệu genbank (NCBI). Đồng thời, dữ liệu giải trình tự Sanger (VCT07, VCT34, VCT40, VCT65, VCT75, VCT87, VCT94, VCT107, VCT110) được chú giải bằng công cụ **Prokka** nhằm xác định vị trí và trình tự protein NS1.

Các trình tự protein được tổng hợp và thực hiện dóng hàng bằng công cụ **ClustalW**. Sau đó, độ tin cậy của việc dóng hàng được kiểm tra bổ sung bằng cách sử dụng chương trình **BioEdit**.

Các biến thể được phát hiện ở 9 trình tự Sanger được thống kê ở **Bảng thống kê** phần **Kết quả**

### Kết quả phân tích biến thể vùng NS1

Các biến thể chỉ được xác định dựa vào vùng dóng hàng của 9 mẫu Sanger với hệ gene tham chiếu và chỉ có các vị trí dẫn đến biến đổi acid amin.

Bảng thống kê:

|Vùng gene|Vị trí base|Số lượng đột biến|Tỷ lệ đột biến|Base tham chiếu|Base đột biến|Loại đột biến|Đột biến acid amin|VCT07|VCT34|VCT40|VCT65|VCT75|VCT87|VCT94|VCT107|VCT110|
|---------|-----------|-----------------|--------------|---------------|-------------|-------------|------------------|-----|-----|------|-----|----|-----|-----|------|------|
|NS1|2040|2|2/9|G|A|missense|E476K|0|1|0|0|0|0|0|0|1|
|NS1|2077|1|1/9|G|A|missense|G488E|0|0|0|0|0|0|1|0|0|
|NS1|2275|7|7/9|T|C|missense|F554S|0|1|0|1|1|1|1|1|1|
|NS1|2286|9|9/9|T|C|missense|S558P|1|1|1|1|1|1|1|1|1|
|NS1|2307|1|1/9|G|A|missense|A565T|0|0|0|0|1|0|0|0|0|
|NS1|2394|1|1/9|G|A|missense|V594I|0|0|0|0|1|0|0|0|0|
|NS1|2520|1|1/9|C|T|missense|P635L|0|0|0|1|0|0|0|0|0|
|VP1|2710|2|2/2|G|C|missense|V30L|1|-|-|-|1|-|-|-|-|
|VP1|2915|2|2/2|G|A|missense|S98N|1|-|-|-|1|-|-|-|-|
|VP1|3400|1|1/2|G|A|missense|A260T|1|-|-|-|0|-|-|-|-|

## Phân tích biến thể vùng VP1

### Dữ liệu vùng VP1

Dữ liệu đầu vào được sử dụng là các protein VP1 thu được từ các hệ gene tham chiếu của B19 trên NCBI và của 9 mẫu Sanger từ công cụ **Prokka**

|ID|Tên chủng|Vị trí vùng NS1 (bp)|Độ dài (bp)|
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
|VCT07|VCT07|1243-2085|843|
|VCT75|VCT75|1243-2058|816|

### Phương pháp phân tích biến thể vùng VP1

Các trình tự protein VP1 của những trình tự tham chiếu được thu thập ở cơ sở dữ liệu genbank (NCBI). Đồng thời, dữ liệu giải trình tự Sanger (VCT07, VCT75) được chú giải bằng công cụ **Prokka** để xác định trình tự protein VP1. Các trình tự còn lại không phát hiện protein VP1.

Các trình tự protein được tổng hợp và thực hiện dóng hàng bằng công cụ **ClustalW**. Sau đó, độ tin cậy của việc dóng hàng được kiểm tra bổ sung bằng cách sử dụng chương trình **BioEdit**.

Bảng thống kê biến thể protein được tóm tắt ở phần **Kết quả**

### Kết quả phân tích biến thể vùng VP1

Các biến thể chỉ được xác định dựa vào vùng dóng hàng của 2 mẫu Sanger với hệ gene tham chiếu và chỉ có các vị trí dẫn đến biến đổi acid amin.

Bảng thống kê:

|Vùng gene|Vị trí base|Số lượng đột biến|Tỷ lệ đột biến|Base tham chiếu|Base đột biến|Loại đột biến|Đột biến acid amin|VCT07|VCT34|VCT40|VCT65|VCT75|VCT87|VCT94|VCT107|VCT110|
|---------|-----------|-----------------|--------------|---------------|-------------|-------------|------------------|-----|-----|------|-----|----|-----|-----|------|------|
|NS1|2040|2|2/9|G|A|missense|E476K|0|1|0|0|0|0|0|0|1|
|NS1|2077|1|1/9|G|A|missense|G488E|0|0|0|0|0|0|1|0|0|
|NS1|2275|7|7/9|T|C|missense|F554S|0|1|0|1|1|1|1|1|1|
|NS1|2286|9|9/9|T|C|missense|S558P|1|1|1|1|1|1|1|1|1|
|NS1|2307|1|1/9|G|A|missense|A565T|0|0|0|0|1|0|0|0|0|
|NS1|2394|1|1/9|G|A|missense|V594I|0|0|0|0|1|0|0|0|0|
|NS1|2520|1|1/9|C|T|missense|P635L|0|0|0|1|0|0|0|0|0|
|VP1|2710|2|2/2|G|C|missense|V30L|1|-|-|-|1|-|-|-|-|
|VP1|2915|2|2/2|G|A|missense|S98N|1|-|-|-|1|-|-|-|-|
|VP1|3400|1|1/2|G|A|missense|A260T|1|-|-|-|0|-|-|-|-|

## Phân tích biến thể vùng VP2

9 mẫu Sanger đều không phát hiện các vùng protein VP2 nên phần phân tích này sẽ không tiến hành