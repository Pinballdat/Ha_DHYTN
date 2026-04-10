# Báo cáo xây dựng cây phân loài của các mẫu HBV

## Xây dựng cây phân loài (Lần 1)

Chín mẫu giải trình tự bao gồm: 35, 76, 77, 122, 128, 156, 163, 177 và 180 được phân tích cùng với 37 trình tự tham chiếu HBV thu thập từ cơ sở dữ liệu NCBI. Các trình tự được dóng hàng bằng công cụ MAFFT, sau đó sử dụng để xây dựng cây phân loài bằng IQ-TREE2 dựa trên phương pháp Maximum Likelihood (ML) với 1.000 bootstrap. Kết quả cây phân loài được trực quan hóa bằng công cụ iTOL và trình bày dưới dạng cây chữ nhật (Rectangular tree).

- Nhận xét:

    - Các mẫu 156, 163 và 177 nằm trong nhánh HBV genotype C. Trong đó, mẫu 156 và 177 tạo thành một nhánh con với giá trị bootstrap 55, cho thấy mối quan hệ di truyền tương đối gần với mức hỗ trợ trung bình. Nhánh này tiếp tục gom cụm với mẫu 163 với bootstrap 99, thể hiện độ tin cậy rất cao
    - Mẫu 180 nằm trong nhánh chứa các trình tự tham chiếu HBVB3, với giá trị bootstrap dao động từ 56–62, phản ánh mối quan hệ tiến hóa phù hợp với genotype B, mặc dù mức hỗ trợ chỉ ở mức trung bình
    - Các mẫu 35, 76, 77, 122 và 128 đều thuộc nhánh HBV genotype B, cùng cụm với các trình tự tham chiếu HBVB1, HBVB2 và HBVB4. Cụm này được hỗ trợ bởi bootstrap từ 66–79, cho thấy việc gán genotype B là tương đối ổn định, song vẫn tồn tại sự đa dạng di truyền nội nhóm

## Xây dựng cây phân loài (Lần 2)

Bảy mẫu giải trình tự gồm: 35, 122, 128, 156, 163, 177 và 180 được phân tích cùng 37 trình tự tham chiếu HBV từ NCBI. Quy trình dóng hàng, xây dựng cây và đánh giá độ tin cậy được thực hiện tương tự lần 1 (MAFFT, IQ-TREE2, ML, 1.000 bootstrap). Cây phân loài được trực quan hóa bằng iTOL và trình bày dưới dạng cây tròn (Circular tree)

- Nhận xét:

    - Các genotype của 44 mẫu HBV được phân tách rõ ràng thành các nhánh tương ứng, cho thấy độ phân giải tốt của cây phân loài
    - Các mẫu 156, 163 và 177 tiếp tục nằm trong nhánh HBV genotype C. Mẫu 156 và 177 tạo thành nhánh con với bootstrap 75, thể hiện mối quan hệ di truyền gần với mức hỗ trợ khá. Nhánh này gom cụm với mẫu 163 với bootstrap 97, phản ánh độ tin cậy rất cao
    - Mẫu 35 thuộc HBV genotype B, nhưng tách thành một nhánh riêng biệt với bootstrap 98, cho thấy sự khác biệt di truyền rõ rệt so với các mẫu B còn lại
    - Các mẫu 122, 128 và 180 cùng nằm trong nhánh HBV genotype B. Trong đó, mối quan hệ giữa 122 và 180 tương đối gần (bootstrap 71), trong khi việc mẫu 128 gom cụm với nhánh này chỉ được hỗ trợ ở mức thấp (bootstrap 36), cho thấy độ không chắc chắn trong mối quan hệ nội nhóm

## Xây dựng cây phân loài toàn bộ

Hai mươi ba mẫu giải trình tự gồm: 24, 26, 35, 39, 50, 53, 71, 122, 128, 130, 156, 163, 170, 175, 177, 180, P26, P62, P76, P77, P82, P145 và P218 được phân tích cùng với 37 trình tự tham chiếu HBV từ NCBI. Các trình tự được dóng hàng bằng MAFFT, sau đó xây dựng cây phân loài bằng IQ-TREE2 theo phương pháp Maximum Likelihood với 1.000 bootstrap. Kết quả được trực quan hóa bằng iTOL dưới dạng cây không gốc (Unrooted tree)

- Nhận xét:

    - 60 mẫu HBV được phân chia rõ ràng thành các nhánh genotype khác nhau, phản ánh cấu trúc di truyền tổng thể của tập dữ liệu
    - Các mẫu 24, 26, 35, 122 và 128 thuộc HBV genotype B với mức hỗ trợ bootstrap trung bình, đồng thời thể hiện sự đa dạng di truyền nội nhóm cao
    - Mẫu 180 cũng thuộc genotype B, với bootstrap 59, cho thấy mức hỗ trợ trung bình
    - Các mẫu P26, P62, P76 và P77 nằm trong genotype B và tạo thành một cụm tương đối ổn định, với giá trị bootstrap từ trung bình đến cao
    - Mẫu 39 thuộc nhánh HBVB3, tách biệt rõ ràng khỏi các phân nhóm B khác với bootstrap 79
    - Các mẫu 130, 156, 163, 175, 177, 50, 53 và 71 thuộc HBV genotype C, tuy nhiên các nhánh con trong nhóm này có giá trị bootstrap thấp, cho thấy mối quan hệ tiến hóa chưa ổn định
    - Các mẫu P82, P145 và P218 thuộc genotype C, tạo thành một cụm với mối quan hệ di truyền gần và bootstrap từ trung bình đến cao
    - Mẫu 170 gom cụm với nhánh HBV genotype G, với bootstrap 64, phản ánh mức hỗ trợ trung bình