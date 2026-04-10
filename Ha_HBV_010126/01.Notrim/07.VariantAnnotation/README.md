# Báo cáo phân tích biến thể các mẫu HBV (Vùng gene S)

## 1. Phương pháp

### 1.1. Tiền xử lý dữ liệu

- Các kết quả định dạng AB1 được biến đổi thành định dạng FASTQ bằng công cụ seqret thuộc emboss

### 1.2. Dóng hàng với trình tự tham chiếu

- Trình tự tham chiếu được lựa chọn là trình tự DNA của vùng gene S (Vị trí 157-837) thuộc Hepatitis B virus (strain ayw) với mã NCBI Reference Sequence là NC_003977.2
- Số lượng mẫu tham gia dóng hàng với trình tự tham chiếu bao gồm 16 mẫu như sau: 24, 26, 35, 39, 50, 53, 71, 122, 128, 130, 156, 163, 170, 175, 177, 180
- 16 mẫu với định dạng FASTQ được dóng hàng với trình tự tham chiếu bằng công cụ minimap2 để thu được các kết quả dóng hàng với định dạng SAM
- Sau đó, các kết quả dóng hàng định dạng SAM được biến đổi và sắp xếp theo tọa độ thành kết quả dóng hàng định dạng BAM bằng công cụ samtools sort
- Cuối cùng, 16 kết quả định dạng BAM được tổng hợp thành một kết quả duy nhất bằng công cụ samtools merge

### 1.3. Xác định và chú giải biến thể

- Các biến thể được xác định từ kết quả dóng hàng bằng công cụ bcftools, thu được kết quả biến thể dưới định dạng VCF.
- Cuối cùng, công cụ snpEff được sử dụng để chú giải ảnh hưởng của các biến thể lên gene và protein. Kết quả này được thống kê trong báo cáo

### 1.4. Xây dựng cây phân loài

- 16 mẫu ban đầu bao gồm: 24, 26, 35, 39, 50, 53, 71, 122, 128, 130, 156, 163, 170, 175, 177, 180 kết hợp với 37 trình tự tham chiếu của HBV trên NCBI được dóng hàng bằng công cụ MAFFT. Sau đó, kết quả dóng hàng được ứng dụng để xây dựng cây phân loài dựa vào công cụ IQ-TREE2. Cây phân loài dựa vào phương pháp Maximum Likehood với bootstrap là 1000. Cuối cùng, cây thô được trực quan hoá bằng công cụ iTOL.

## 2. Kết quả

### 2.1. Kết quả xác định và chú giải biến thể

Bảng 2.1. Bảng thống kê tổng hợp biến thể

|STT|Hệ gene tham chiếu|Vị trí base|Số lượng đột biến|Tỷ lệ đột biến|Base tham chiếu|Base đột biến|Loại đột biến|Vị trí acid amin đột biến|Acid amin tham chiếu|Acid amin đột biến|24|26|35|39|50|53|71|122|128|130|156|163|170|175|177|180|
|---|------------------|-----------|-----------------|--------------|---------------|-------------|-------------|-------------------------|--------------------|------------------|--|--|--|--|--|--|--|---|---|---|---|---|---|---|---|---|
|1|NC_003977.2:157-837|351|1|0.0625|C|T|synonymous|117|Ser|Ser|0|0|0|0|0|0|0|0|0|0|0|0|1|0|0|0|
|2|NC_003977.2:157-837|354|6|0.375|G|C|synonymous|118|Thr|Thr|1|1|0|1|0|0|0|1|1|0|0|0|0|0|0|1|
|3|NC_003977.2:157-837|364|15|0.9375|C|A|synonymous|122|Arg|Arg|1|1|1|1|1|1|1|1|1|1|0|1|1|1|1|1|
|4|NC_003977.2:157-837|365|10|0.625|G|A|missense|122|Arg|Gln|0|0|0|0|1|1|1|0|0|1|1|1|1|1|1|1|
|5|NC_003977.2:157-837|366|8|0.5|G|A|synonymous|122|Arg|Arg|1|1|1|1|0|0|0|1|1|0|0|0|1|0|0|1|
|6|NC_003977.2:157-837|369|1|0.0625|C|A|synonymous|123|Thr|Thr|0|0|0|0|0|0|0|0|0|0|0|0|1|0|0|0|
|7|NC_003977.2:157-837|374|16|1|T|C|missense|125|Met|Thr|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|
|8|NC_003977.2:157-837|377|-|-|C|T|missense|126|Thr|Ile|0|0|0|0|0|1|1|0|0|1|1|- (K)|0|1|1|0|
|9|NC_003977.2:157-837|379|16|1|A|C|missense|127|Thr|Pro|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|
|10|NC_003977.2:157-837|390|1|0.0625|A|C|synonymous|130|Gly|Gly|0|0|0|0|0|0|0|0|0|0|0|0|1|0|0|0|
|11|NC_003977.2:157-837|392|1|0.0625|C|A|missense|131|Thr|Asn|0|0|0|0|0|0|0|0|0|0|0|0|1|0|0|0|
|12|NC_003977.2:157-837|397|2|0.125|A|T|missense|133|Met|Leu|0|0|0|0|0|0|0|1|0|0|0|0|0|0|0|1|
|13|NC_003977.2:157-837|401|15|0.9375|A|T|missense|134|Tyr|Phe|1|1|1|1|1|1|1|1|1|1|1|1|0|1|1|1|
|14|NC_003977.2:157-837|408|-|-|C|T,A|synonymous|136|Ser|Ser|2|2|2|2|- (W)|1|1|2|0|1|1|1|2|1|1|2
|15|NC_003977.2:157-837|420|15|0.9375|C|A|synonymous|140|Thr|Thr|1|1|1|1|1|1|1|1|1|1|1|1|0|1|1|1|
|16|NC_003977.2:157-837|427|8|0.5|T|A|missense|143|Ser|Thr|1|1|1|1|0|0|0|1|1|0|0|0|1|0|0|1|
|17|NC_003977.2:157-837|438|7|0.4375|T|C|synonymous|146|Asn|Asn|1|1|1|1|0|0|0|1|1|0|0|0|0|0|0|1|
|18|NC_003977.2:157-837|444|8|0.5|C|T|synonymous|148|Thr|Thr|0|0|0|0|1|1|1|0|0|1|1|1|0|1|1|0|
|19|NC_003977.2:157-837|465|15|0.9375|C|T|synonymous|155|Ser|Ser|1|1|1|0|1|1|1|1|1|1|1|1|1|1|1|1|
|20|NC_003977.2:157-837|473|1|0.0625|T|C|missense|158|Phe|Ser|1|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|
|21|NC_003977.2:157-837|476|16|1|G|C|missense|159|Gly|Ala|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|1|
|22|NC_003977.2:157-837|479|8|0.5|A|G|missense|160|Lys|Arg|0|0|0|0|1|1|1|0|0|1|1|1|0|1|1|0|
|23|NC_003977.2:157-837|482|7|0.4375|T|A|missense|161|Phe|Tyr|1|1|1|1|0|0|0|1|1|0|0|0|0|0|0|1|
|24|NC_003977.2:157-837|503|15|0.9375|C|T|missense|168|Ala|Val|1|1|1|1|1|1|1|1|1|1|1|1|0|1|1|1|
|25|NC_003977.2:157-837|513|7|0.4375|C|T|synonymous|171|Ser|Ser|1|1|1|1|0|0|0|1|1|0|0|0|0|0|0|1|
|26|NC_003977.2:157-837|521|1|0.0625|G|A|missense|174|Ser|Asn|0|0|0|0|0|0|0|0|0|0|1|0|0|0|0|0|
|27|NC_003977.2:157-837|530|1|0.0625|T|C|missense|177|Val|Ala|0|0|0|0|1|0|0|0|0|0|0|0|0|0|0|0|
|28|NC_003977.2:157-837|570|8|0.5|T|C|synonymous|190|Val|Val|1|1|1|1|0|0|0|1|1|0|0|0|1|0|0|1|
|29|NC_003977.2:157-837|594|-|-|G|A|missense|198|Met|Ile|0|0|1|0|0|0|0|- (R)|1|0|0|0|0|0|0|0|
|30|NC_003977.2:157-837|599|3|0.1875|A|T|missense|200|Tyr|Phe|0|0|0|1|0|0|0|0|0|0|0|0|0|1|0|1|
|31|NC_003977.2:157-837|600|1|0.0625|T|C|synonymous|200|Tyr|Tyr|0|0|0|1|0|0|0|0|0|0|0|0|0|0|0|0|
|32|NC_003977.2:157-837|606|1|0.0625|G|T|synonymous|202|Gly|Gly|1|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|
|33|NC_003977.2:157-837|608|-|-|C|G|missense|203|Pro|Arg|0|0|0|0|1|0|0|- (S)|0|0|0|0|0|0|0|0|
|34|NC_003977.2:157-837|611|1|0.0625|G|A|missense|204|Ser|Asn|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|1|
|35|NC_003977.2:157-837|612|1|0.0625|T|A|missense|204|Ser|Arg|0|0|0|0|0|0|0|0|1|0|0|0|0|0|0|0|

- Nhận xét:

    - Kết quả phân tích xác định được 35 biến thể của 16 mẫu trên vùng gene S của HBV (NC_003977.2:157–837)
    - Các đột biến ở vị trí 364, 374, 379, 401, 420, 465, 476, 503 chiếm số lượng và tỷ lệ lớn (15-16 mẫu), mang ý nghĩa đặc trưng cho nhóm mẫu. Mặt khác, có nhiều đột biến chiếm số lượng và tỷ lệ mẫu nhỏ (1-3 mẫu), có thể là đột biến phát sinh cho từng cá thể.
    - Số lượng các biến thể thuộc nhóm missense variants (Gây biến đổi acid amin) là 20/35 và đa số nằm ở các vị trí có tỷ lệ đột biến cao ở nhiều mẫu (374, 379, 476, 503)
    - Ngoài ra, ở một số vị trí biến thể có xuất hiện các ambiguous base (Các base không được xác định rõ ràng), bao gồm: K (G/T), W (A/T), R (A/G), S (C/G). Các vị trí base này cần phân tích sâu thêm để thực hiện chuẩn hóa và chuyển đổi sang A/T/G/C

![Variant Barchart](16sample_mutation_rate_1.png)

### 2.2. Xây dựng cây phân loài
