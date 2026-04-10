# Báo cáo phân tích biến thể các vùng NS1, VP1, VP2 (Viêm khớp dạng thấp)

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
|VKDK31|VKDK31|87-1250|1164|
|VKDK34|VKDK34|87-1250|1164|
|VKDK47|VKDK47|87-1250|1164|
|VKDK49|VKDK49|87-1250|1164|
|VKDK62|VKDK62|87-1250|1164|
|VKDK71|VKDK71|87-1250|1164|
|VKDK77|VKDK|87-1250|1164|
|VKDK91|VKDK91|87-1250|1164|
|VKDK99|VKDK99|87-1250|1164|
|VKDK159|VKDK159|87-1250|1164|
|VKM30|VKM30|87-1249|1164|
|VKM77|VKM77|87-1250|1164|
|VKM100|VKM100|87-1250|1164|

### Phương pháp phân tích biến thể vùng NS1

Các trình tự protein NS1 của những trình tự tham chiếu được thu thập ở cơ sở dữ liệu Genbank (NCBI). Đồng thời, dữ liệu giải trình tự Sanger (VKDK31, VKDK34, VKDK47, VKDK49, VKDK62, VKDK71, VKDK77, VKDK91, VKDK99, VKDK159, VKM30, VKM77, VKM100) được chú giải bằng công cụ **Prokka** nhằm xác định vị trí và trình tự protein NS1.

Các trình tự protein được tổng hợp và thực hiện dóng hàng bằng công cụ **ClustalW**. Sau đó, độ tin cậy của việc dóng hàng được kiểm tra bổ sung bằng cách sử dụng chương trình **BioEdit**.

Các biến thể được phát hiện ở 13 trình tự Sanger được thống kê ở **Bảng thống kê** phần **Kết quả**

### Kết quả phân tích biến thể vùng NS1

Các biến thể chỉ được xác định dựa vào vùng dóng hàng của 13 mẫu Sanger với hệ gene tham chiếu và chỉ có các vị trí dẫn đến biến đổi acid amin.

- Bảng thống kê:

|Vùng gene|Vị trí base|Số lượng đột biến|Tỷ lệ đột biến|Base tham chiếu|Base đột biến|Loại đột biến|Đột biến acid amin|VKDK31|VKDK34|VKDK47|VKDK49|VKDK62|VKDK71|VKDK77|VKDK91|VKDK99|VKDK159|VKM30|VKM77|VKM100|
|---------|-----------|-----------------|--------------|---------------|-------------|-------------|------------------|------|-----|-------|------|------|------|-----|-------|------|------|------|------|------|
|NS1|2040|2|2/13|G|A|missense|E476K|0|0|0|0|0|0|0|0|1|0|1|0|0|
|NS1|2275|9|9/13|T|C|missense|F554S|1|1|1|0|1|0|0|1|1|1|1|1|0|
|NS1|2277|2|2/13|G|A|missense|V555I|0|0|0|0|0|1|1|0|0|0|0|0|0|
|NS1|2286|10|10/13|T|C|missense|S558P|1|1|1|0|1|0|0|1|1|1|1|1|1|
|NS1|2302|3|3/13|T|C|missense|V563A|0|0|0|1|0|1|1|0|0|0|0|0|0|
|NS1|2307|1|1/13|G|A|missense|A565T|0|0|0|0|1|0|0|0|0|0|0|0|0|
|NS1|2394|1|1/13|G|A|missense|V594I|0|0|0|0|1|0|0|0|0|0|0|0|0|
|VP1|2710|5|5/7|G|C|missense|V30L|-|1|-|-|1|0|0|-|1|-|1|1|-|
|VP1|2773|2|2/7|A|C|missense|N51H|-|0|-|-|0|1|1|-|0|-|0|0|-|
|VP1|2812|1|1/7|G|A|missense|A64T|-|0|-|-|0|0|0|-|0|-|0|1|-|
|VP1|2826|1|1/7|T|A|missense|N68K|-|0|-|-|1|0|0|-|0|-|0|0|-|
|VP1|2899|2|2/7|G|A|missense|A93T|-|0|-|-|0|1|1|-|0|-|0|0|-|
|VP1|2915|4|4/6|G|A|missense|S98N|-|1|-|-|-|0|0|-|1|-|1|1|-|
|VP1|3365|2|2/5|T|C|missense|V248A|-|-|-|-|-|1|1|-|0|-|0|0|-|
|VP1|3380|1|1/5|G|T|missense|S253I|-|-|-|-|-|0|0|-|0|-|0|1|-|
|VP1|3398|2|2/5|G|C|missense|S259T|-|-|-|-|-|1|1|-|0|-|0|0|-|
|VP1|3413|1|1/5|C|G|missense|T264S|-|-|-|-|-|0|0|-|0|-|0|1|-|
|VP1|3425|1|1/5|C|G|missense|S268C|-|-|-|-|-|0|0|-|0|-|0|1|-|
|VP1|3752|1|1/1|C|G|missense|S377C|-|-|-|-|-|-|-|-|1|-|-|-|-|
|VP1|4220|1|1/1|A|G|missense|N533S|-|-|-|-|-|-|-|-|1|-|-|-|-|
|VP1|4232|1|1/1|G|C|missense|G537A|-|-|-|-|-|-|-|-|1|-|-|-|-|
|VP1|4288|1|1/1|C|A|missense|R556T|-|-|-|-|-|-|-|-|1|-|-|-|-|
|VP1|4289|1|1/1|G|C|missense|R556T|-|-|-|-|-|-|-|-|1|-|-|-|-|

## Phân tích biến thể vùng VP1

### Dữ liệu vùng VP1

Dữ liệu đầu vào được sử dụng là các protein VP1 thu được từ các hệ gene tham chiếu của B19 trên NCBI và của 7 mẫu Sanger từ công cụ **Prokka**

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
|VKDK34|VKDK34|1243-1581|339|
|VKDK62|VKDK62|1243-1524|282|
|VKDK71|VKDK71|1243-2058|816|
|VKDK77|VKDK77|1243-2106|864|
|VKDK99|VKDK99|1243-2970|1728|
|VKM30|VKM30|1243-2058|816|
|VKM77|VKM77|1243-2163|921|

### Phương pháp phân tích biến thể vùng VP1

Các trình tự protein VP1 của những trình tự tham chiếu được thu thập ở cơ sở dữ liệu genbank (NCBI). Đồng thời, dữ liệu giải trình tự Sanger (VKDK34, VKDK62, VKDK71, VKDK77, VKDK99, VKM30, VKM77) được chú giải bằng công cụ **Prokka** để xác định trình tự protein VP1. Các trình tự còn lại không phát hiện protein VP1.

Các trình tự protein được tổng hợp và thực hiện dóng hàng bằng công cụ **ClustalW**. Sau đó, độ tin cậy của việc dóng hàng được kiểm tra bổ sung bằng cách sử dụng chương trình **BioEdit**.

Bảng thống kê biến thể protein được tóm tắt ở phần **Kết quả**

### Kết quả phân tích biến thể vùng VP1

Các biến thể chỉ được xác định dựa vào vùng dóng hàng của 7 mẫu Sanger với hệ gene tham chiếu và chỉ có các vị trí dẫn đến biến đổi acid amin.

- Bảng thống kê:

|Vùng gene|Vị trí base|Số lượng đột biến|Tỷ lệ đột biến|Base tham chiếu|Base đột biến|Loại đột biến|Đột biến acid amin|VKDK31|VKDK34|VKDK47|VKDK49|VKDK62|VKDK71|VKDK77|VKDK91|VKDK99|VKDK159|VKM30|VKM77|VKM100|
|---------|-----------|-----------------|--------------|---------------|-------------|-------------|------------------|------|-----|-------|------|------|------|-----|-------|------|------|------|------|------|
|NS1|2040|2|2/13|G|A|missense|E476K|0|0|0|0|0|0|0|0|1|0|1|0|0|
|NS1|2275|9|9/13|T|C|missense|F554S|1|1|1|0|1|0|0|1|1|1|1|1|0|
|NS1|2277|2|2/13|G|A|missense|V555I|0|0|0|0|0|1|1|0|0|0|0|0|0|
|NS1|2286|10|10/13|T|C|missense|S558P|1|1|1|0|1|0|0|1|1|1|1|1|1|
|NS1|2302|3|3/13|T|C|missense|V563A|0|0|0|1|0|1|1|0|0|0|0|0|0|
|NS1|2307|1|1/13|G|A|missense|A565T|0|0|0|0|1|0|0|0|0|0|0|0|0|
|NS1|2394|1|1/13|G|A|missense|V594I|0|0|0|0|1|0|0|0|0|0|0|0|0|
|VP1|2710|5|5/7|G|C|missense|V30L|-|1|-|-|1|0|0|-|1|-|1|1|-|
|VP1|2773|2|2/7|A|C|missense|N51H|-|0|-|-|0|1|1|-|0|-|0|0|-|
|VP1|2812|1|1/7|G|A|missense|A64T|-|0|-|-|0|0|0|-|0|-|0|1|-|
|VP1|2826|1|1/7|T|A|missense|N68K|-|0|-|-|1|0|0|-|0|-|0|0|-|
|VP1|2899|2|2/7|G|A|missense|A93T|-|0|-|-|0|1|1|-|0|-|0|0|-|
|VP1|2915|4|4/6|G|A|missense|S98N|-|1|-|-|-|0|0|-|1|-|1|1|-|
|VP1|3365|2|2/5|T|C|missense|V248A|-|-|-|-|-|1|1|-|0|-|0|0|-|
|VP1|3380|1|1/5|G|T|missense|S253I|-|-|-|-|-|0|0|-|0|-|0|1|-|
|VP1|3398|2|2/5|G|C|missense|S259T|-|-|-|-|-|1|1|-|0|-|0|0|-|
|VP1|3413|1|1/5|C|G|missense|T264S|-|-|-|-|-|0|0|-|0|-|0|1|-|
|VP1|3425|1|1/5|C|G|missense|S268C|-|-|-|-|-|0|0|-|0|-|0|1|-|
|VP1|3752|1|1/1|C|G|missense|S377C|-|-|-|-|-|-|-|-|1|-|-|-|-|
|VP1|4220|1|1/1|A|G|missense|N533S|-|-|-|-|-|-|-|-|1|-|-|-|-|
|VP1|4232|1|1/1|G|C|missense|G537A|-|-|-|-|-|-|-|-|1|-|-|-|-|
|VP1|4288|1|1/1|C|A|missense|R556T|-|-|-|-|-|-|-|-|1|-|-|-|-|
|VP1|4289|1|1/1|G|C|missense|R556T|-|-|-|-|-|-|-|-|1|-|-|-|-|

## Phân tích biến thể vùng VP2

13 mẫu Sanger đều không phát hiện các vùng protein VP2 nên phần phân tích này sẽ không tiến hành.