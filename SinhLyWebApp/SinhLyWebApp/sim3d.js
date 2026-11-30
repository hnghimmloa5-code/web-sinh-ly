(function () {
  const LIBRARY = {"MAU": [{"name": "1. Đông cầm máu & Mạng lưới Fibrin", "img": "models/dong_cam_mau_fibrin_3d", "phases": [{"name": "Pha 1: Hoạt hóa & Kết tập Tiểu cầu", "x": 19, "y": 52, "zoom": 1.85, "desc": "<strong>Cầm máu kỳ đầu (Guyton Ch.37):</strong> Tiểu cầu biến dạng mọc chân giả tua rua, giải phóng ADP & Thromboxane A2 kết dính tạo nút tiểu cầu."}, {"name": "Pha 2: Mạng lưới sợi Fibrin giam giữ Hồng cầu", "x": 50, "y": 50, "zoom": 1.85, "desc": "<strong>Đông máu huyết tương:</strong> Thrombin cắt Fibrinogen hòa tan thành các sợi <strong>Fibrin không hòa tan</strong> đan chéo giam chặt hồng cầu đĩa lõm hai mặt."}, {"name": "Pha 3: Cục máu đông hoàn chỉnh bịt vết rách", "x": 82, "y": 46, "zoom": 1.85, "desc": "<strong>Co cục máu đông & Bịt thành mạch:</strong> Cục huyết khối ổn định bịt kín tổn thương nội mô, ngăn máu thoát ra ngoài."}]}, {"name": "2. Ngưng kết nhóm máu ABO", "img": "models/ngung_ket_nhom_mau_abo_3d", "phases": [{"name": "Pha 1: Kháng nguyên bề mặt hồng cầu", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Hệ nhóm máu ABO (Guyton Ch.36):</strong> Kháng nguyên ngưng kết A/B nằm trên màng hồng cầu quyết định tính tương thích khi truyền máu."}, {"name": "Pha 2: Kháng thể IgM gắn cầu nối", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Phản ứng Kháng nguyên–Kháng thể:</strong> Kháng thể IgM huyết tương nhận diện và gắn vào kháng nguyên lạ trên màng hồng cầu."}, {"name": "Pha 3: Ngưng kết hồng cầu & Tan máu", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Tai biến truyền máu:</strong> Các hồng cầu kết cụm thành đám gây tắc vi mạch và hoạt hóa bổ thể làm vỡ hồng cầu."}]}, {"name": "3. Bạch cầu xuyên mạch & Thực bào", "img": "models/bach_cau_xuyen_mach_thuc_bao_3d", "phases": [{"name": "Pha 1: Lăn & Bám dính nội mô (Selectin/Integrin)", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Đáp ứng viêm (Guyton Ch.34):</strong> Bạch cầu trung tính lăn dọc thành mạch và bám chặt vào phân tử ICAM-1 trên tế bào nội mô."}, {"name": "Pha 2: Xuyên mạch (Diapedesis) & Hóa ứng động", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Thoát mạch:</strong> Bạch cầu biến dạng chui qua khe nối tế bào nội mô tiến về ổ viêm theo bậc thang hóa chất."}, {"name": "Pha 3: Thực bào & Tiêu hủy vi khuẩn", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Thực bào (Phagocytosis):</strong> Chân giả bao vây vi khuẩn tạo túi thực bào, hòa màng với lysosome giải phóng enzym tiêu hủy."}]}], "TIM_MACH": [{"name": "1. Phản xạ Áp thụ cảm thể (Huyết áp)", "img": "models/phan_xa_ap_thu_cam_the_3d", "phases": [{"name": "Pha 1: Huyết áp tăng -> Căng Áp thụ cảm thể", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Baroreceptor xoang cảnh & quai ĐMC (Guyton Ch.18):</strong> Huyết áp tăng làm căng thành mạch, kích thích áp thụ cảm thể tăng tần số phát xung."}, {"name": "Pha 2: Dẫn truyền dây IX, X về Hành não", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Trung tâm vận mạch:</strong> Xung theo dây Hering (IX) và dây X về nhân bó đơn độc (NTS), ức chế vùng co mạch C1 và kích thích dây X."}, {"name": "Pha 3: Giãn tiểu động mạch & Giảm nhịp tim", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Điều hòa ngược âm:</strong> Giảm tổng kháng lực ngoại vi (TPR) và cung lượng tim, đưa huyết áp trở về bình thường."}]}, {"name": "2. Hệ Renin–Angiotensin–Aldosterone (RAAS)", "img": "models/he_thong_raas_3d", "phases": [{"name": "Pha 1: Thận tiết Renin -> Angiotensin I", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Điều hòa huyết áp dài hạn (Guyton Ch.19):</strong> Giảm áp suất tưới máu thận kích thích tế bào cận cầu thận tiết Renin cắt Angiotensinogen."}, {"name": "Pha 2: Men chuyển ACE tại Phổi tạo Angiotensin II", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Hoạt hóa tại mao mạch phổi:</strong> Enzym ACE chuyển Angiotensin I thành chất co mạch cực mạnh <strong>Angiotensin II</strong>."}, {"name": "Pha 3: Co mạch AT1 & Tiết Aldosterone giữ Na⁺/H₂O", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Phục hồi huyết áp:</strong> Angiotensin II gắn thụ thể AT1 co tiểu động mạch và kích thích vỏ thượng thận tiết Aldosterone giữ muối nước."}]}, {"name": "3. Chu chuyển tim & Đóng mở Van tim", "img": "models/chu_chuyen_tim_van_tim_3d", "phases": [{"name": "Pha 1: Tâm nhĩ thu & Đổ đầy thất", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Kỳ Tâm trương (Guyton Ch.9):</strong> Van nhĩ-thất (2 lá, 3 lá) mở rộng cho máu từ tâm nhĩ đổ xuống tâm thất."}, {"name": "Pha 2: Co đồng thể tích (Đóng van Nhĩ-Thất)", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Tiếng tim T1:</strong> Áp suất tâm thất tăng vọt đóng sập van 2 lá và 3 lá, tất cả 4 van tim đều đóng kín."}, {"name": "Pha 3: Tâm thất thu tống máu (Mở van ĐMC)", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Kỳ Tống máu:</strong> Áp suất thất trái vượt 80 mmHg mở tung van tổ chim động mạch chủ đẩy máu ra đại tuần hoàn."}]}, {"name": "4. Hệ dẫn truyền tự động Tim", "img": "models/he_dan_truyen_tim_3d", "phases": [{"name": "Pha 1: Nút Xoang (SA) phát nhịp 70–80 lần/phút", "x": 20, "y": 45, "zoom": 1.8, "desc": "<strong>Chủ nhịp tim (Guyton Ch.10):</strong> Kênh rò Na⁺/Ca²⁺ tại nút xoang tự khử cực tạo xung động lan tỏa khắp hai tâm nhĩ."}, {"name": "Pha 2: Nút Nhĩ–Thất (AV) làm chậm xung 0.1s", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Thời gian nghỉ nhĩ-thất:</strong> Xung chậm lại tại nút AV giúp tâm nhĩ bóp hết máu xuống tâm thất trước khi thất co."}, {"name": "Pha 3: Bó His & Mạng Purkinje khử cực thất", "x": 82, "y": 55, "zoom": 1.8, "desc": "<strong>Dẫn truyền siêu tốc (4 m/s):</strong> Mạng lưới Purkinje truyền xung đồng bộ khắp cơ tâm thất tạo lực tống máu tối ưu."}]}], "HO_HAP": [{"name": "1. Phế nang & Mao mạch trao đổi khí", "img": "models/phe_nang_mao_mach_trao_doi_khi_3d", "phases": [{"name": "Pha 1: Khí O₂ vào lòng Phế nang (PO₂=104 mmHg)", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Thông khí phế nang (Guyton Ch.40):</strong> Không khí giàu O₂ đi tới tận phế nang, tạo chênh lệch phân áp lớn qua màng hô hấp."}, {"name": "Pha 2: Khuếch tán O₂ vào Hồng cầu (Gắn Hb)", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Trao đổi khí tại phổi:</strong> O₂ khuếch tán qua 6 lớp màng hô hấp vào mao mạch phổi gắn thuận nghịch với Hemoglobin."}, {"name": "Pha 3: Thải trừ CO₂ từ máu tĩnh mạch ra ngoài", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Khuếch tán ngược chiều:</strong> CO₂ (PCO₂=45 mmHg) khuếch tán nhanh gấp 20 lần O₂ vào phế nang để thở ra."}]}, {"name": "2. Cơ hoành & Lồng ngực thông khí phổi", "img": "models/co_hoanh_long_nguc_thong_khi_3d", "phases": [{"name": "Pha 1: Hít vào bình thường (Cơ hoành hạ thấp)", "x": 25, "y": 50, "zoom": 1.75, "desc": "<strong>Cơ học hô hấp (Guyton Ch.38):</strong> Cơ hoành co hạ xuống 1–2 cm, áp suất khoang màng phổi âm thêm (-7.5 cmH₂O) kéo phổi nở ra."}, {"name": "Pha 2: Hít vào gắng sức (Cơ liên sườn ngoài)", "x": 55, "y": 50, "zoom": 1.75, "desc": "<strong>Tăng thể tích lồng ngực:</strong> Xương sườn nâng lên đẩy xương ức ra trước, áp suất phế nang giảm xuống -1 cmH₂O hút khí vào."}, {"name": "Pha 3: Thở ra thụ động (Tính đàn hồi phổi)", "x": 82, "y": 50, "zoom": 1.75, "desc": "<strong>Đàn hồi phổi & Sức căng bề mặt:</strong> Cơ hoành giãn đẩy lên trên, áp suất phế nang tăng (+1 cmH₂O) đẩy khí ra ngoài."}]}, {"name": "3. Hóa thụ cảm thể & Trung tâm hô hấp", "img": "models/hoa_thu_cam_the_trung_tam_ho_hap_3d", "phases": [{"name": "Pha 1: Giảm PO₂ / Tăng H⁺ kích thích Thể cảnh", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Hóa thụ cảm thể ngoại biên (Guyton Ch.42):</strong> Thể cảnh & thể chủ nhạy cảm khi PO₂ < 60 mmHg, phát xung theo dây IX, X."}, {"name": "Pha 2: Ion H⁺ kích thích vùng nhạy cảm hành não", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Hóa thụ cảm thể trung ương:</strong> CO₂ qua hàng rào máu não tạo H⁺ kích thích trực tiếp trung tâm hô hấp hành não."}, {"name": "Pha 3: Tăng tần số & Biên độ hô hấp", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Điều hòa thông khí:</strong> Nhóm nơron hô hấp lưng (DRG) phát xung mạnh xuống thần kinh hoành tăng đào thải CO₂."}]}], "TIEU_HOA": [{"name": "1. Vi nhung mao ruột & Hấp thu SGLT1", "img": "models/vi_nhung_mao_ruot_sglt1_3d", "phases": [{"name": "Pha 1: Tăng diện tích hấp thu gấp 600 lần", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Cấu trúc niêm mạc ruột non (Guyton Ch.66):</strong> Nếp gấp Kerckring, nhung mao và vi nhung mao bờ bàn chải tối ưu hóa hấp thu."}, {"name": "Pha 2: Đồng vận chuyển Na⁺–Glucose (SGLT1)", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Hấp thu tích cực thứ phát:</strong> Bơm Na⁺/K⁺ đáy bên tạo bậc thang kéo đồng thời 2 Na⁺ và 1 Glucose qua kênh SGLT1."}, {"name": "Pha 3: Dưỡng chất vào Mao mạch & Mạch dưỡng chấp", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Vận chuyển về gan & bạch huyết:</strong> Đường/Axit amin vào tĩnh mạch cửa; Chylomicron mỡ vào ống dưỡng chấp trung tâm."}]}, {"name": "2. Tế bào viền dạ dày & Bơm Proton HCl", "img": "models/te_bao_vien_da_day_bom_proton_3d", "phases": [{"name": "Pha 1: Histamin (H2), Gastrin, ACh (M3) kích thích", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Điều hòa tiết dịch vị (Guyton Ch.65):</strong> Ba chất kích thích gắn thụ thể màng làm hòa màng các kênh tiểu quản nội bào."}, {"name": "Pha 2: Bơm Proton H⁺/K⁺-ATPase bơm H⁺", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Bài tiết acid mạnh:</strong> Bơm H⁺/K⁺-ATPase vận chuyển tích cực H⁺ vào lòng dạ dày đổi lấy ion K⁺."}, {"name": "Pha 3: Kết hợp H⁺ + Cl⁻ tạo HCl & Sóng kiềm máu", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>pH dịch vị ~ 0.8:</strong> Cl⁻ đi qua kênh Cl⁻ tạo HCl, đồng thời HCO₃⁻ khuếch tán vào máu gây hiện tượng kiềm sau ăn."}]}, {"name": "3. Tiểu thùy gan, Túi mật & Tụy ngoại tiết", "img": "models/tieu_thuy_gan_tui_mat_tuy_ngoai_tiet_3d", "phases": [{"name": "Pha 1: Tế bào gan bài tiết Muối mật", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Tiêu hóa lipid (Guyton Ch.65):</strong> Muối mật nhũ tương hóa các hạt mỡ lớn thành hạt nhũ tương siêu nhỏ."}, {"name": "Pha 2: Hormon CCK co Túi mật & Tiết enzym Tụy", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Cholecystokinin (CCK):</strong> Mỡ trong tá tràng kích thích tiết CCK làm co bóp túi mật, giãn cơ vòng Oddi và tiết Lipase tụy."}, {"name": "Pha 3: Secretin kích thích tiết dịch tụy giàu HCO₃⁻", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Trung hòa acid vị tràng:</strong> Acid HCl kích thích tiết Secretin làm ống tụy bài tiết dịch kiềm HCO₃⁻ bảo vệ niêm mạc tá tràng."}]}], "TIET_NIEU": [{"name": "1. Tiểu cầu thận & Màng lọc cầu thận", "img": "models/tieu_cau_than_mang_loc_3d", "phases": [{"name": "Pha 1: Áp suất thủy tĩnh cầu thận (60 mmHg)", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Động lực siêu lọc (Guyton Ch.27):</strong> Áp suất máu trong búi mao mạch cầu thận đẩy nước và chất hòa tan qua thành mạch."}, {"name": "Pha 2: Màng lọc 3 lớp tích điện âm ngăn Protein", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Hàng rào chọn lọc:</strong> Nội mô có lỗ thủng, màng đáy tích điện âm và khe chân giả Podocyte giữ lại Albumin."}, {"name": "Pha 3: Áp suất lọc hữu hiệu +10 mmHg tạo dịch lọc", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>GFR = 125 mL/phút:</strong> Dịch lọc không chứa protein đi vào khoang Bowman đổ xuống ống lượn gần."}]}, {"name": "2. Nephron, Quai Henle & Ống góp (ADH)", "img": "models/nephron_quai_henle_ong_gop_adh_3d", "phases": [{"name": "Pha 1: Tái hấp thu 65% Na⁺ & Glucose tại Ống gần", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Tái hấp thu đẳng trương (Guyton Ch.28):</strong> Bơm Na⁺/K⁺ đáy bên kéo theo nước, Glucose và Axit amin trở lại máu."}, {"name": "Pha 2: Nhánh lên dày Quai Henle tạo tủy ưu trương", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Cơ chế nhân ngược dòng:</strong> Bơm Na⁺-K⁺-2Cl⁻ đưa muối ra dịch kẽ nâng độ thẩm thấu tủy thận lên 1200 mOsm/L."}, {"name": "Pha 3: Hormon ADH mở kênh Aquaporin-2 ở Ống góp", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Cô đặc nước tiểu (Guyton Ch.29):</strong> ADH gắn thụ thể V2 chèn kênh nước Aquaporin-2 tái hấp thu nước tối đa."}]}, {"name": "3. Bộ máy cận cầu thận (Macula Densa)", "img": "models/bo_may_can_cau_than_macula_densa_3d", "phases": [{"name": "Pha 1: Tế bào vết đặc cảm nhận nồng độ NaCl", "x": 22, "y": 50, "zoom": 1.8, "desc": "<strong>Feedback ống–cầu thận (Guyton Ch.27):</strong> Tế bào Macula densa ở đầu ống lượn xa đo lưu lượng NaCl đi qua."}, {"name": "Pha 2: Co tiểu động mạch đến khi NaCl tăng cao", "x": 52, "y": 50, "zoom": 1.8, "desc": "<strong>Tự điều hòa GFR:</strong> Khi GFR quá cao, Macula densa giải phóng ATP/Adenosine làm co tiểu động mạch đến."}, {"name": "Pha 3: Tiết Renin & Co tiểu động mạch đi khi NaCl giảm", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Bảo vệ mức lọc:</strong> Khi NaCl giảm, tế bào cận cầu thận tiết Renin tạo Angiotensin II co tiểu động mạch đi giữ vững GFR."}]}], "NOI_TIET": [{"name": "1. Hormon Peptid & Thụ thể màng (cAMP)", "img": "models/hormon_peptid_thu_the_mang_camp_3d", "phases": [{"name": "Pha 1: Hormon gắn thụ thể cặp Protein Gs", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Chất truyền tin thứ hai (Guyton Ch.75):</strong> Hormon tan trong nước gắn thụ thể xuyên màng hoạt hóa tiểu đơn vị Gs."}, {"name": "Pha 2: Adenylyl Cyclase chuyển ATP thành cAMP", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Khuếch đại tín hiệu:</strong> Enzym Adenylyl Cyclase xúc tác tạo hàng loạt phân tử cAMP trong bào tương."}, {"name": "Pha 3: cAMP hoạt hóa Protein Kinase A (PKA)", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Đáp ứng sinh lý nhanh:</strong> PKA phosphoryl hóa các enzym đích gây thay đổi chuyển hóa tế bào tức thì."}]}, {"name": "2. Hormon Steroid & Thụ thể nhân ADN", "img": "models/hormon_steroid_thu_the_nhan_adn_3d", "phases": [{"name": "Pha 1: Khuếch tán trực tiếp qua lớp kép Phospholipid", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Bản chất tan trong lipid (Guyton Ch.75):</strong> Cortisol, Aldosterone, Estrogen, Testosterone dễ dàng đi xuyên màng tế bào."}, {"name": "Pha 2: Gắn thụ thể bào tương/nhân tạo phức hợp", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Hoạt hóa thụ thể nội bào:</strong> Phức hợp Hormon–Thụ thể di chuyển vào nhân tế bào gắn lên vùng HRE của ADN."}, {"name": "Pha 3: Phiên mã mRNA & Tổng hợp Protein mới", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Tác dụng chậm nhưng kéo dài:</strong> Ribosome dịch mã mRNA tạo các enzym và protein cấu trúc mới."}]}, {"name": "3. Trục Hạ đồi – Tuyến yên – Tuyến giáp", "img": "models/truc_ha_doi_tuyen_yen_tuyen_giap_3d", "phases": [{"name": "Pha 1: Hạ đồi tiết TRH qua hệ mạch cửa", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Chỉ huy nội tiết (Guyton Ch.76):</strong> Vùng hạ đồi bài tiết TRH theo tĩnh mạch cửa dưới đồi–yên xuống thùy trước tuyến yên."}, {"name": "Pha 2: Tuyến yên tiết TSH kích thích Nang giáp", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Tổng hợp T3, T4:</strong> TSH kích thích bơm Iod, iod hóa Thyroglobulin giải phóng T3 (mạnh) và T4 vào máu."}, {"name": "Pha 3: Feedback âm của T3/T4 tự do", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Cân bằng chuyển hóa:</strong> Nồng độ T3/T4 tăng cao ức chế ngược lên tuyến yên và hạ đồi giảm tiết TSH."}]}], "SINH_DUC": [{"name": "1. Nang noãn, Đỉnh LH phóng noãn & Hoàng thể", "img": "models/nang_noan_phong_noan_hoang_the_3d", "phases": [{"name": "Pha 1: FSH kích thích Nang noãn & Tiết Estrogen", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Giai đoạn nang noãn (Guyton Ch.82):</strong> FSH làm tế bào hạt tăng sinh, tạo hốc nang và bài tiết Estrogen."}, {"name": "Pha 2: Đỉnh LH ngày 14 gây Vỡ nang Phóng noãn", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Feedback dương Estrogen:</strong> Nồng độ Estrogen cao kích hoạt đỉnh LH làm vỡ thành nang giải phóng noãn bào."}, {"name": "Pha 3: Hoàng thể tiết Progesterone & Estrogen", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Giai đoạn hoàng thể:</strong> LH biến tế bào hạt thành hoàng thể tiết Progesterone làm dày và chế tiết nội mạc tử cung."}]}, {"name": "2. Ống sinh tinh, Tế bào Sertoli & Leydig", "img": "models/ong_sinh_tinh_sertoli_leydig_3d", "phases": [{"name": "Pha 1: LH kích thích tế bào Leydig tiết Testosterone", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Nội tiết nam (Guyton Ch.81):</strong> Tế bào kẽ Leydig nằm ngoài ống sinh tinh bài tiết Testosterone dưới tác dụng của LH."}, {"name": "Pha 2: FSH & Testosterone kích thích tế bào Sertoli", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Quá trình sinh tinh:</strong> Tế bào Sertoli tạo hàng rào máu–tinh hoàn, tiết ABP giữ Testosterone cao nuôi dưỡng tinh trùng."}, {"name": "Pha 3: Feedback âm Testosterone & Inhibin", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Điều hòa ngược:</strong> Testosterone ức chế GnRH/LH; Inhibin từ tế bào Sertoli ức chế chọn lọc FSH tuyến yên."}]}, {"name": "3. Thụ tinh, Làm tổ & Bánh nhau", "img": "models/thu_tinh_lam_to_banh_nhau_3d", "phases": [{"name": "Pha 1: Thụ tinh ở 1/3 ngoài vòi tử cung", "x": 20, "y": 50, "zoom": 1.8, "desc": "<strong>Phản ứng cực đầu & Vỏ (Guyton Ch.83):</strong> Tinh trùng xuyên qua màng trong suốt, phản ứng vỏ ngăn đa thụ tinh."}, {"name": "Pha 2: Phôi nang làm tổ & Tiết hCG duy trì Hoàng thể", "x": 50, "y": 50, "zoom": 1.8, "desc": "<strong>Ngày thứ 6–7:</strong> Lá nuôi hợp bào xâm nhập nội mạc tử cung và tiết hCG giữ hoàng thể không thoái hóa."}, {"name": "Pha 3: Bánh nhau đảm nhiệm nội tiết thai kỳ", "x": 82, "y": 50, "zoom": 1.8, "desc": "<strong>Từ tuần thứ 12:</strong> Bánh nhau tự bài tiết Progesterone, Estrogen và hCS (hPL) nuôi dưỡng thai nhi."}]}], "THAN_KINH": [{"name": "1. Khe Synap & Thụ cảm thể (α, β, M, N)", "img": "models/khe_synap_thu_cam_the_alpha_beta_m_n_3d", "phases": [{"name": "Pha 1: Kênh Ca²⁺ mở & Hòa màng túi Synap", "x": 18, "y": 50, "zoom": 1.85, "desc": "<strong>Cúc tận cùng trước Synap (Guyton Ch.45):</strong> Xung điện thế hoạt động mở kênh Ca²⁺ đóng mở theo điện thế, dòng Ca²⁺ đi vào làm các túi synap hòa màng."}, {"name": "Pha 2: Gắn Thụ cảm thể α, β, M, N", "x": 50, "y": 50, "zoom": 1.85, "desc": "<strong>Thụ cảm thể tự chủ (Guyton Ch.61):</strong> Noradrenalin gắn <strong>α₁</strong> (co mạch), <strong>β₁</strong> (tăng nhịp tim), <strong>β₂</strong> (giãn phế quản); Acetylcholin gắn <strong>M₂</strong> (chậm tim) và <strong>Nₘ</strong> (cơ vân)."}, {"name": "Pha 3: Mở kênh Ion & Điện thế sau Synap", "x": 82, "y": 50, "zoom": 1.85, "desc": "<strong>EPSP & IPSP:</strong> Mở kênh Na⁺ gây khử cực hưng phấn (EPSP), hoặc mở kênh K⁺/Cl⁻ gây ưu phân cực ức chế (IPSP)."}]}, {"name": "2. Co cơ vân Actin–Myosin & Eo Ranvier", "img": "models/co_co_van_actin_myosin_eo_ranvier_3d", "phases": [{"name": "Pha 1: Dẫn truyền nhảy cóc Eo Ranvier", "x": 18, "y": 50, "zoom": 1.85, "desc": "<strong>Dẫn truyền thần kinh (Guyton Ch.5):</strong> Bao Myelin cách điện buộc dòng Na⁺ khử cực nhảy vọt từ eo Ranvier này sang eo kế tiếp với tốc độ tới 100 m/s."}, {"name": "Pha 2: Ca²⁺ gắn Troponin C bộc lộ Actin", "x": 50, "y": 50, "zoom": 1.85, "desc": "<strong>Kích thích – Co cơ (Guyton Ch.6):</strong> Lưới cơ tương phóng thích Ca²⁺ gắn Troponin C kéo Tropomyosin rời khỏi vị trí hoạt động trên sợi mảnh Actin."}, {"name": "Pha 3: Cầu nối Myosin kéo trượt (ATP)", "x": 82, "y": 50, "zoom": 1.85, "desc": "<strong>Cơ chế trượt sợi:</strong> Đầu Myosin thủy phân ATP, gập góc 45° kéo sợi Actin trượt vào trung tâm đĩa A làm ngắn đơn vị co cơ Sarcomere."}]}]};
  let currentCode = 'MAU', currentSub = 0, currentPhase = 0;
  let canvas, ctx, offCanvas, offCtx, animId;
  let rotX = 0.08, rotY = -0.12, targetRotX = 0.08, targetRotY = -0.12;
  let scale = 1.0, targetScale = 1.0, panX = 0, panY = 0, targetPanX = 0, targetPanY = 0;
  let isDrag = false, startX = 0, startY = 0, isPaused = false;
  let meshCols = 140, meshRows = 82, gridPts = [], imgReady = false;

  function getList(code) {
    return Object.getOwnPropertyDescriptor(LIBRARY, code)?.value || LIBRARY.MAU;
  }

  function buildHeightMesh(img) {
    offCanvas = document.createElement('canvas');
    offCanvas.width = meshCols;
    offCanvas.height = meshRows;
    offCtx = offCanvas.getContext('2d');
    offCtx.drawImage(img, 0, 0, meshCols, meshRows);
    const data = offCtx.getImageData(0, 0, meshCols, meshRows).data;
    gridPts = [];
    for (let r = 0; r < meshRows; r++) {
      const row = [];
      for (let c = 0; c < meshCols; c++) {
        const idx = (r * meshCols + c) * 4;
        const lum = (0.299 * data.at(idx) + 0.587 * data.at(idx + 1) + 0.114 * data.at(idx + 2)) / 255;
        row.push({
          x: (c / (meshCols - 1) - 0.5) * 340,
          y: (r / (meshRows - 1) - 0.5) * 195,
          z: (lum - 0.35) * 58,
          color: `rgb(${data.at(idx)},${data.at(idx + 1)},${data.at(idx + 2)})`
        });
      }
      gridPts.push(row);
    }
    imgReady = true;
  }

  function project3D(x, y, z, w, h) {
    const cy = Math.cos(rotY), sy = Math.sin(rotY);
    const cx = Math.cos(rotX), sx = Math.sin(rotX);
    const x1 = x * cy - z * sy;
    const z1 = z * cy + x * sy;
    const y2 = y * cx - z1 * sx;
    const z2 = z1 * cx + y * sx;
    const fov = 460 * scale;
    const s = fov / (fov + z2 + 240);
    return { px: w / 2 + panX + x1 * s, py: h / 2 + panY + y2 * s };
  }

  function drawBioCell(px, py, rx, ry, angle, c1, c2, glow) {
    ctx.save();
    ctx.translate(px, py);
    ctx.rotate(angle);
    if (glow) { ctx.shadowColor = c1; ctx.shadowBlur = 12; }
    const g = ctx.createRadialGradient(-rx * 0.25, -ry * 0.25, 1, 0, 0, Math.max(rx, ry));
    g.addColorStop(0, c1);
    g.addColorStop(1, c2);
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.ellipse(0, 0, Math.max(2, rx), Math.max(2, ry), 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  function renderPhysiologyOverlay(time, w, h, gx, gy, imgName) {
    const t = time * 0.001;

    if (imgName.includes('bach_cau')) {
      if (currentPhase === 0) {
        const c = (t * 0.35) % 1;
        const p = project3D(gx - 55 + c * 110, gy + Math.sin(c * 18) * 3, 35, w, h);
        drawBioCell(p.px, p.py, 13, 13, c * 8, '#ffffff', '#94a3b8', true);
      } else if (currentPhase === 1) {
        const c = (t * 0.4) % 1, sq = Math.sin(c * Math.PI);
        const p = project3D(gx + Math.sin(c * 6) * 6, gy - 45 + c * 95, 36, w, h);
        drawBioCell(p.px, p.py, 14 - sq * 6, 12 + sq * 8, 0, '#f8fafc', '#64748b', true);
      } else {
        const c = (t * 0.5) % 1;
        const pBac = project3D(gx + 18 * (1 - c), gy, 35, w, h);
        const pWbc = project3D(gx - 8 * (1 - c), gy, 36, w, h);
        if (c < 0.75) drawBioCell(pBac.px, pBac.py, 6, 4, t * 2, '#4ade80', '#15803d', true);
        drawBioCell(pWbc.px, pWbc.py, 16 + Math.sin(t * 6) * 2, 15, 0, '#f8fafc', '#64748b', true);
      }
      return;
    }
    if (imgName.includes('fibrin')) {
      for (let i = 0; i < 7; i++) {
        const raw = (t * 0.45 + i * 0.14) % 1;
        const prog = currentPhase === 0 ? raw : Math.min(raw * 1.4, 0.52 + (i % 3) * 0.08);
        const p = project3D(gx - 65 + prog * 130, gy + Math.sin(i * 1.9 + t * 3) * (currentPhase === 0 ? 18 : 8), 35, w, h);
        drawBioCell(p.px, p.py, 10, 6.5, Math.sin(t * 2 + i) * 0.4, '#f87171', '#991b1b', false);
      }
      return;
    }
    if (imgName.includes('abo')) {
      const pull = currentPhase === 0 ? 0 : (0.5 + 0.5 * Math.sin(t * 2));
      for (let i = 0; i < 6; i++) {
        const ang = (i / 6) * Math.PI * 2 + t * 0.4, dist = 38 * (1 - pull * 0.65);
        const p = project3D(gx + Math.cos(ang) * dist, gy + Math.sin(ang) * dist, 35, w, h);
        drawBioCell(p.px, p.py, 9.5, 6.5, ang, '#f87171', '#991b1b', pull > 0.5);
      }
      return;
    }
    if (imgName.includes('ap_thu_cam_the')) {
      for (let i = 0; i < 6; i++) {
        const c = (t * 0.75 + i * 0.16) % 1;
        const p = project3D(gx - 40 + c * 80, gy + (currentPhase === 1 ? 15 : -15) * Math.sin(c * Math.PI), 36, w, h);
        drawBioCell(p.px, p.py, 5.5, 5.5, 0, currentPhase === 1 ? '#38bdf8' : '#fef08a', '#ca8a04', true);
      }
      return;
    }
    if (imgName.includes('raas')) {
      for (let i = 0; i < 6; i++) {
        const c = (t * 0.55 + i * 0.16) % 1;
        const p = project3D(gx - 55 + c * 110, gy - Math.sin(c * Math.PI) * 24, 36, w, h);
        drawBioCell(p.px, p.py, 6.5, 6.5, 0, c > 0.5 ? '#f87171' : '#fef08a', '#b91c1c', true);
      }
      return;
    }
    if (imgName.includes('chu_chuyen_tim')) {
      const open = Math.abs(Math.sin(t * 3.5)) * 18;
      const pTop = project3D(gx, gy - 8 - open, 36, w, h);
      const pBot = project3D(gx, gy + 8 + open, 36, w, h);
      drawBioCell(pTop.px, pTop.py, 14, 4, -0.3, '#fef08a', '#d97706', true);
      drawBioCell(pBot.px, pBot.py, 14, 4, 0.3, '#fef08a', '#d97706', true);
      for (let i = 0; i < 5; i++) {
        const c = (t * 0.8 + i * 0.2) % 1;
        const pB = project3D(gx - 35 + c * 75, gy + Math.sin(i + t * 4) * 8, 35, w, h);
        drawBioCell(pB.px, pB.py, 7, 5, 0, '#f87171', '#991b1b', true);
      }
      return;
    }
    if (imgName.includes('dan_truyen_tim')) {
      const c = (t * 0.65) % 1;
      const p = project3D(gx - 48 + c * 96, gy + Math.sin(c * Math.PI * 3) * 16, 36, w, h);
      drawBioCell(p.px, p.py, 9, 9, 0, '#fef08a', '#eab308', true);
      return;
    }
    if (imgName.includes('co_hoanh')) {
      const breath = Math.sin(t * 2.2) * 22;
      const pDia = project3D(gx, gy + 15 + breath, 36, w, h);
      drawBioCell(pDia.px, pDia.py, 36, 7, 0, '#fb7185', '#9f1239', true);
      return;
    }
    if (currentCode === 'HO_HAP') {
      for (let i = 0; i < 5; i++) {
        const c = (t * 0.55 + i * 0.2) % 1;
        const pO2 = project3D(gx - 45 + c * 90, gy - 12 + Math.sin(i + t * 3) * 7, 35, w, h);
        const pCO2 = project3D(gx + 45 - c * 90, gy + 12 + Math.cos(i + t * 3) * 7, 35, w, h);
        drawBioCell(pO2.px, pO2.py, 5.5, 5.5, 0, '#f87171', '#b91c1c', true);
        drawBioCell(pCO2.px, pCO2.py, 5.5, 5.5, 0, '#38bdf8', '#0369a1', true);
      }
      return;
    }
    if (currentCode === 'TIEU_HOA') {
      for (let i = 0; i < 6; i++) {
        const c = (t * 0.5 + i * 0.16) % 1;
        const isProton = imgName.includes('te_bao_vien');
        const cx = isProton ? gx + Math.sin(i * 2) * 18 : gx - 45 + c * 90;
        const cy = isProton ? gy + 35 - c * 70 : gy + Math.sin(c * 8 + i) * 10;
        const p = project3D(cx, cy, 36, w, h);
        drawBioCell(p.px, p.py, 6, 6, 0, i % 2 === 0 ? '#fde047' : '#34d399', '#047857', true);
      }
      return;
    }
    if (currentCode === 'TIET_NIEU') {
      for (let i = 0; i < 6; i++) {
        const c = (t * 0.55 + i * 0.16) % 1;
        const cx = currentPhase === 0 ? gx - 40 + c * 80 : gx + Math.sin(i) * 20;
        const cy = currentPhase === 0 ? gy + Math.sin(i * 1.5) * 14 : gy - 35 + c * 70;
        const p = project3D(cx, cy, 36, w, h);
        drawBioCell(p.px, p.py, 5.5, 5.5, 0, '#38bdf8', '#0284c7', true);
      }
      return;
    }
    if (currentCode === 'NOI_TIET') {
      for (let i = 0; i < 6; i++) {
        const c = (t * 0.55 + i * 0.16) % 1;
        const cx = gx - 45 + c * 90;
        const cy = gy + Math.cos(c * Math.PI * 2 + i) * 14;
        const p = project3D(cx, cy, 36, w, h);
    if (currentCode === 'SINH_DUC') {
      const c = (t * 0.4) % 1;
      const pOvum = project3D(gx - 35 + c * 75, gy - Math.sin(c * Math.PI) * 18, 36, w, h);
      drawBioCell(pOvum.px, pOvum.py, 11, 11, 0, '#f472b6', '#be185d', true);
      for (let s = 0; s < 4; s++) {
        const sc = (t * 0.7 + s * 0.25) % 1;
        const pSp = project3D(gx - 45 + sc * 85, gy + (s - 1.5) * 10 + Math.sin(t * 10 + s) * 3, 35, w, h);
        drawBioCell(pSp.px, pSp.py, 6, 3, 0, '#fef08a', '#ca8a04', true);
      }
      return;
    }
    if (imgName.includes('co_co') && currentPhase === 2) {
      const slide = (0.5 + 0.5 * Math.sin(t * 2.5)) * 26;
      const pL = project3D(gx - 42 + slide, gy, 36, w, h);
      const pR = project3D(gx + 42 - slide, gy, 36, w, h);
      drawBioCell(pL.px, pL.py, 15, 5, 0, '#38bdf8', '#0369a1', true);
      drawBioCell(pR.px, pR.py, 15, 5, 0, '#38bdf8', '#0369a1', true);
    } else {
      for (let k = 0; k < 5; k++) {
        const step = ((t * 0.9 + k * 0.2) % 1);
        const cx = currentPhase === 0 ? gx - 50 + Math.floor(step * 4) * 28 : gx + Math.sin(k * 2) * 18;
        const cy = currentPhase === 0 ? gy : gy - 32 + step * 68;
        const p = project3D(cx, cy, 36, w, h);
        drawBioCell(p.px, p.py, 5.5, 5.5, 0, '#fef08a', '#d97706', true);
      }
    }
  }

  function renderMesh3D(t) {
    animId = requestAnimationFrame(renderMesh3D);
    const box = document.getElementById('sim3d-canvas');
    if (!box || !canvas) return;
    box.style.height = '380px'; const w = canvas.width = box.clientWidth || 640; const h = canvas.height = box.clientHeight || 380;

    rotX += (targetRotX - rotX) * 0.12;
    rotY += (targetRotY - rotY) * 0.12;
    scale += (targetScale - scale) * 0.12;
    panX += (targetPanX - panX) * 0.12;
        drawBioCell(p.px, p.py, 6, 6, 0, imgName.includes('camp') ? '#c084fc' : '#fef08a', '#6b21a8', true);
      }
      return;
    }

    if (currentCode === 'SINH_DUC') {
      const c = (t * 0.4) % 1;
      const pOvum = project3D(gx - 35 + c * 75, gy - Math.sin(c * Math.PI) * 18, 36, w, h);
      drawBioCell(pOvum.px, pOvum.py, 11, 11, 0, '#f472b6', '#be185d', true);
      for (let s = 0; s < 4; s++) {
        const sc = (t * 0.7 + s * 0.25) % 1;
        const pSp = project3D(gx - 45 + sc * 85, gy + (s - 1.5) * 10 + Math.sin(t * 10 + s) * 3, 35, w, h);
        drawBioCell(pSp.px, pSp.py, 6, 3, 0, '#fef08a', '#ca8a04', true);
      }
      return;
    }
    if (imgName.includes('co_co') && currentPhase === 2) {
      const slide = (0.5 + 0.5 * Math.sin(t * 2.5)) * 26;
      const pL = project3D(gx - 42 + slide, gy, 36, w, h);
      const pR = project3D(gx + 42 - slide, gy, 36, w, h);
      drawBioCell(pL.px, pL.py, 15, 5, 0, '#38bdf8', '#0369a1', true);
      drawBioCell(pR.px, pR.py, 15, 5, 0, '#38bdf8', '#0369a1', true);
    } else {
      for (let k = 0; k < 5; k++) {
        const step = ((t * 0.9 + k * 0.2) % 1);
        const cx = currentPhase === 0 ? gx - 50 + Math.floor(step * 4) * 28 : gx + Math.sin(k * 2) * 18;
        const cy = currentPhase === 0 ? gy : gy - 32 + step * 68;
        const p = project3D(cx, cy, 36, w, h);
        drawBioCell(p.px, p.py, 5.5, 5.5, 0, '#fef08a', '#d97706', true);
      }
    }
  }

  function renderMesh3D(t) {
    animId = requestAnimationFrame(renderMesh3D);
    const box = document.getElementById('sim3d-canvas');
    if (!box || !canvas) return;
    box.style.height = '380px'; const w = canvas.width = box.clientWidth || 640; const h = canvas.height = box.clientHeight || 380;

    rotX += (targetRotX - rotX) * 0.12;
    rotY += (targetRotY - rotY) * 0.12;
    scale += (targetScale - scale) * 0.12;
    panX += (targetPanX - panX) * 0.12;
    panY += (targetPanY - panY) * 0.12;

    const time = isPaused ? 0 : t;
    if (!isDrag && !isPaused) {
      targetRotY = Math.sin(time * 0.0009) * 0.22;
      targetRotX = Math.cos(time * 0.0007) * 0.10;
    }

    ctx.fillStyle = '#050a14';
    ctx.fillRect(0, 0, w, h);
    if (!imgReady) return;

    const freq = currentCode === 'TIM_MACH' ? 0.0068 : (currentCode === 'HO_HAP' ? 0.003 : 0.0042);
    const pulseAmp = isPaused ? 1.0 : (1.0 + 0.24 * Math.sin(time * freq));

    const proj = gridPts.map((row, r) => row.map((pt, c) => {
      const wave = isPaused ? 0 : Math.sin(time * 0.0038 + c * 0.12 + r * 0.08) * 4.5;
      return project3D(pt.x, pt.y, pt.z * pulseAmp + wave, w, h);
    }));

    for (let r = 0; r < meshRows - 1; r++) {
      const rowProj = proj.at(r);
      const nextProj = proj.at(r + 1);
      const rowGrid = gridPts.at(r);
      for (let c = 0; c < meshCols - 1; c++) {
        const p00 = rowProj.at(c), p10 = rowProj.at(c + 1), p11 = nextProj.at(c + 1), p01 = nextProj.at(c);
        ctx.beginPath();
        ctx.moveTo(p00.px, p00.py);
        ctx.lineTo(p10.px, p10.py);
        ctx.lineTo(p11.px, p11.py);
        ctx.lineTo(p01.px, p01.py);
        ctx.closePath();
        ctx.fillStyle = rowGrid.at(c).color;
        ctx.fill();
      }
    }

    const list = getList(currentCode);
    const model = list.at(currentSub) || list.at(0);
    const ph = model.phases.at(currentPhase);
    if (ph) {
      const gx = (ph.x / 100 - 0.5) * 340;
      const gy = (ph.y / 100 - 0.5) * 195;
      if (!isPaused) renderPhysiologyOverlay(time, w, h, gx, gy, model.img);

      const gp = project3D(gx, gy, 34, w, h);
      const pulse = 13 + 5 * Math.sin(time * 0.006);
      ctx.save();
      ctx.strokeStyle = 'rgba(250, 204, 21, 0.75)';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.arc(gp.px, gp.py, pulse, 0, Math.PI * 2);
      ctx.stroke();
      ctx.restore();
    }
  }

  let touchMode = 'rotate', lastPinchDist = 0;

  function loadReliefModel(basePath) {
    const box = document.getElementById('sim3d-canvas');
    imgReady = false;
    cancelAnimationFrame(animId);
    box.style.height = '380px';
    box.innerHTML = `
      <div style="position:relative;width:100%;height:380px;overflow:hidden;background:#050a14">
        <canvas id="relief-canvas" style="width:100%;height:380px;display:block;cursor:grab;touch-action:none"></canvas>
        <div id="relief-missing" style="display:none;position:absolute;inset:0;flex-direction:column;align-items:center;justify-content:center;padding:20px;text-align:center;color:#94a3b8;gap:8px;background:#050a14">
          <strong style="color:#38bdf8;font-size:15px">🖼️ Chưa tìm thấy ảnh nguồn để dựng khối 3D</strong>
          <span style="font-size:13px">Hãy chép ảnh vào thư mục:<br><code style="color:#fbbf24">SinhLyWebApp/SinhLyWebApp/${basePath}.png</code></span>
        </div>
        <div style="position:absolute;top:10px;right:10px;display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end;z-index:10">
          <button id="btn-mode-move" class="btn-ghost" style="padding:4px 10px;background:rgba(15,23,42,.88);border-color:#38bdf8;color:#38bdf8">🔄 Đang: Xoay 3D</button>
          <button id="btn-z-in" class="btn-ghost" style="padding:4px 10px;background:rgba(15,23,42,.88)">➕</button>
          <button id="btn-z-out" class="btn-ghost" style="padding:4px 10px;background:rgba(15,23,42,.88)">➖</button>
          <button id="btn-z-rst" class="btn-ghost" style="padding:4px 10px;background:rgba(15,23,42,.88)">↺ Về giữa</button>
        </div>
      </div>
    `;
    canvas = document.getElementById('relief-canvas');
    ctx = canvas.getContext('2d');

    const btnMode = document.getElementById('btn-mode-move');
    btnMode.onclick = () => {
      touchMode = touchMode === 'rotate' ? 'pan' : 'rotate';
      btnMode.textContent = touchMode === 'pan' ? '✋ Đang: Kéo di chuyển' : '🔄 Đang: Xoay 3D';
      btnMode.style.borderColor = touchMode === 'pan' ? '#10b981' : '#38bdf8';
      btnMode.style.color = touchMode === 'pan' ? '#10b981' : '#38bdf8';
      canvas.style.cursor = touchMode === 'pan' ? 'move' : 'grab';
    };

    // Hỗ trợ chuột (Trái xoay, Phải hoặc Shift+Trái kéo di chuyển tự do)
    canvas.addEventListener('contextmenu', e => e.preventDefault());
    canvas.addEventListener('mousedown', e => {
      isDrag = true;
      startX = e.clientX; startY = e.clientY;
      canvas.dataset.btn = (e.button === 2 || e.shiftKey || touchMode === 'pan') ? 'pan' : 'rotate';
    });
    window.addEventListener('mouseup', () => { isDrag = false; });
    window.addEventListener('mousemove', e => {
      if (!isDrag) return;
      const dx = e.clientX - startX, dy = e.clientY - startY;
      if (canvas.dataset.btn === 'pan') {
        targetPanX += dx;
        targetPanY += dy;
      } else {
        targetRotY += dx * 0.008;
        targetRotX += dy * 0.008;
      }
      startX = e.clientX; startY = e.clientY;
    });

    // Hỗ trợ cảm ứng điện thoại (1 ngón xoay/kéo theo nút chọn, 2 ngón kéo di chuyển + chụm phóng to)
    canvas.addEventListener('touchstart', e => {
      if (e.touches.length === 1) {
        isDrag = true;
        startX = e.touches.item(0).clientX;
        startY = e.touches.item(0).clientY;
      } else if (e.touches.length === 2) {
        isDrag = true;
        const t0 = e.touches.item(0), t1 = e.touches.item(1);
        startX = (t0.clientX + t1.clientX) / 2;
        startY = (t0.clientY + t1.clientY) / 2;
        lastPinchDist = Math.hypot(t1.clientX - t0.clientX, t1.clientY - t0.clientY);
      }
    }, { passive: false });

    canvas.addEventListener('touchmove', e => {
      e.preventDefault();
      if (e.touches.length === 1 && isDrag) {
        const dx = e.touches.item(0).clientX - startX;
        const dy = e.touches.item(0).clientY - startY;
        if (touchMode === 'pan') {
          targetPanX += dx;
          targetPanY += dy;
        } else {
          targetRotY += dx * 0.009;
          targetRotX += dy * 0.009;
        }
        startX = e.touches.item(0).clientX;
        startY = e.touches.item(0).clientY;
      } else if (e.touches.length === 2) {
        const t0 = e.touches.item(0), t1 = e.touches.item(1);
        const midX = (t0.clientX + t1.clientX) / 2;
        const midY = (t0.clientY + t1.clientY) / 2;
        targetPanX += midX - startX;
        targetPanY += midY - startY;
        startX = midX; startY = midY;

        const dist = Math.hypot(t1.clientX - t0.clientX, t1.clientY - t0.clientY);
        if (lastPinchDist > 0) {
          targetScale = Math.max(0.6, Math.min(3.0, targetScale * (dist / lastPinchDist)));
        }
        lastPinchDist = dist;
      }
    }, { passive: false });

    canvas.addEventListener('touchend', () => { isDrag = false; lastPinchDist = 0; });

    canvas.addEventListener('wheel', e => {
      e.preventDefault();
      targetScale = Math.max(0.6, Math.min(3.0, targetScale - e.deltaY * 0.001));
    }, { passive: false });

    document.getElementById('btn-z-in').onclick = () => { targetScale = Math.min(3.0, targetScale + 0.3); };
    document.getElementById('btn-z-out').onclick = () => { targetScale = Math.max(0.6, targetScale - 0.3); };
    document.getElementById('btn-z-rst').onclick = () => { targetScale = 1.15; targetPanX = 0; targetPanY = 0; targetRotX = 0.06; targetRotY = -0.08; };

    const img = new Image();
    img.crossOrigin = "anonymous";
    img.onload = () => { buildHeightMesh(img); renderMesh3D(0); };
    img.onerror = () => {
      if (!img.dataset.triedJpg) { img.dataset.triedJpg = '1'; img.src = basePath + '.jpg'; }
      else { document.getElementById('relief-missing').style.display = 'flex'; }
    };
    img.src = basePath + '.png';
  }

  function setPhase(idx, model) {
    currentPhase = idx;
    const ph = model.phases.at(idx);
    document.querySelectorAll('#sim3d-phases button').forEach((b, i) => {
      b.style.background = i === idx ? 'var(--ac)' : 'rgba(255,255,255,.06)';
      b.style.color = i === idx ? '#080d17' : 'var(--tx)';
    });
    document.getElementById('sim3d-desc').innerHTML = ph.desc;
    const box = document.getElementById('sim3d-canvas');
    if (box) box.style.height = '410px';
    const bw = box ? box.clientWidth : 640;
    targetScale = 1.28;
    targetPanX = ((50 - ph.x) / 100) * bw * 0.28;
    targetPanY = 0;
  }

  function selectModel(subIdx) {
    currentSub = subIdx;
    const list = getList(currentCode);
    const model = list.at(subIdx) || list.at(0);

    document.querySelectorAll('#sim3d-models button').forEach((b, i) => {
      b.style.background = i === subIdx ? '#10b981' : 'rgba(255,255,255,.06)';
      b.style.color = i === subIdx ? '#050a14' : 'var(--tx)';
      b.style.fontWeight = i === subIdx ? '800' : '600';
    });

    loadReliefModel(model.img);
    const phBox = document.getElementById('sim3d-phases');
    phBox.innerHTML = model.phases.map((p, i) => `<button class="btn-ghost" data-p="${i}">${p.name}</button>`).join('');
    phBox.querySelectorAll('button').forEach(b => b.addEventListener('click', () => setPhase(Number(b.dataset.p), model)));
    setPhase(0, model);
  }

  let imageOnlyMode = false;

  function applyViewMode() {
    const btn = document.getElementById('btn-toggle-3d-text');
    const box = document.getElementById('sim3d-canvas');
    const models = document.getElementById('sim3d-models');
    const phases = document.getElementById('sim3d-phases');
    const desc = document.getElementById('sim3d-desc');
    const toolbar = document.getElementById('relief-toolbar');
    const title = document.getElementById('sim3d-title');
    const pauseBtn = document.getElementById('btn-3d-pause');

    if (btn) btn.textContent = imageOnlyMode ? '📋 Hiện toàn bộ' : '🖼️ Chỉ hiện hình ảnh';
    if (models) models.style.display = imageOnlyMode ? 'none' : 'flex';
    if (phases) phases.style.display = imageOnlyMode ? 'none' : 'flex';
    if (desc) desc.style.display = imageOnlyMode ? 'none' : 'block';
    if (toolbar) toolbar.style.display = imageOnlyMode ? 'none' : 'flex';
    if (pauseBtn && pauseBtn.parentElement) {
      pauseBtn.parentElement.style.display = imageOnlyMode ? 'none' : 'flex';
    }
    if (title) {
      title.style.display = imageOnlyMode ? 'none' : 'block';
      if (title.previousElementSibling) {
        title.previousElementSibling.style.display = imageOnlyMode ? 'none' : 'block';
      }
    }
    if (box) {
      box.style.height = imageOnlyMode ? '75vh' : '380px';
    }
    if (imageOnlyMode) {
      targetScale = 1.1;
      targetPanX = 0;
      targetPanY = 0;
    }
  }

  window.openSim3D = function (code) {
    currentCode = code || 'MAU';
    const list = getList(currentCode);
    document.getElementById('sim3d-title').textContent = `Mô hình Nổi khối 3D từ Ảnh Giải phẫu (${list.length} mô hình)`;
    document.getElementById('sim3d-modal').classList.remove('hidden');

    let btnToggle = document.getElementById('btn-toggle-3d-text');
    if (!btnToggle) {
      btnToggle = document.createElement('button');
      btnToggle.id = 'btn-toggle-3d-text';
      btnToggle.className = 'btn-ghost';
      btnToggle.style.cssText = 'margin-right:8px;border-color:#38bdf8;color:#38bdf8;font-weight:700';
      btnToggle.onclick = function () {
        imageOnlyMode = !imageOnlyMode;
        applyViewMode();
      };
      const closeBtn = document.getElementById('btn-close-3d');
      closeBtn.parentNode.insertBefore(btnToggle, closeBtn);
    }

    let modelBar = document.getElementById('sim3d-models');
    if (!modelBar) {
      modelBar = document.createElement('div');
      modelBar.id = 'sim3d-models';
      modelBar.style.cssText = 'display:flex;gap:8px;flex-wrap:wrap;padding-bottom:6px;border-bottom:1px solid var(--bd)';
      const phBox = document.getElementById('sim3d-phases');
      phBox.parentNode.insertBefore(modelBar, phBox);
    }
    modelBar.innerHTML = list.map((m, i) => `<button class="btn-ghost" data-m="${i}">${m.name}</button>`).join('');
    modelBar.querySelectorAll('button').forEach(b => b.addEventListener('click', () => selectModel(Number(b.dataset.m))));
    selectModel(0);
    applyViewMode();
  };

  document.getElementById('btn-close-3d').addEventListener('click', () => {
    cancelAnimationFrame(animId);
    document.getElementById('sim3d-modal').classList.add('hidden');
  });

  const btnPause = document.getElementById('btn-3d-pause');
  if (btnPause) {
    btnPause.onclick = function () {
      isPaused = !isPaused;
      this.textContent = isPaused ? '▶ Tiếp tục' : '⏸ Tạm dừng';
    };
  }
})();
