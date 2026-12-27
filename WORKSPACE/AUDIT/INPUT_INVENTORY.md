# Nguồn và giới hạn kết luận · SE_02 202416568 Trần Thái Minh

2026-12-27T05:07:09+07:00 · xem thêm RESOLVED_ASSIGNMENT.md, input.csv, links.jsonl và EXECUTION_LOG.md.

Bảng lớp tại dòng GitHub 14, 18 thiếu J. Kiểm tra thư viện Drive, toàn bộ tab, danh sách nhánh, tài liệu bàn giao, lịch sử, API releases và tags. Không có tag hoặc release chỉ định mốc giao. Không đủ chứng cứ gắn một cặp commit cho V1/V2. Các kết quả sau chỉ thuộc snapshot ghi rõ. V1 NOT PROVIDED và V2 AMBIGUOUS cho cả hai kho. Nhãn lịch sử không thay thế chứng cứ bàn giao.

## Checklist và tài liệu lớp

Giảng viên, [hướng dẫn chính](https://docs.google.com/document/d/1Th31pCUD_C3ojJhbYKCHD8w8RVzZA4KC/edit), Last-Modified 23/12/2026 11:06:38 GMT, bản đọc AUDIT/guide.txt. Context v4, bảng phân công, mẫu đính kèm và bản xuất RR trực tuyến đã kiểm tra. Tìm trong các tệp lớp, liên kết hướng dẫn và nguồn công khai của HUST cho IT3180 172880. Chưa có hướng dẫn riêng HD-DR05/09 hay thông báo thay thế lịch trong phạm vi đọc được. Không suy diễn từ việc chưa tìm thấy.

- [172880_SE_08_Checklist.xlsx](https://drive.google.com/file/d/12EKXmbElzCopf43nmz0G3ramEF5gfnNi/view) · 08.xlsx 200 70258 Tue, 22 Dec 2026 22:53:13 GMT  · ver1, ver2, Commits & PRs,  Thành viên & Đóng góp · SHA-256 5e37420457b758fb5a93d9cd04b41046bf8a55df4200330d7e85e15efe6a467a

- [172880_SE_08_Checklistv2.xlsx](https://drive.google.com/file/d/1C1IiGQUlYj78OfUwYOe19hLp__B1nqGP/view) · 08v2.xlsx 200 39175 Wed, 23 Dec 2026 13:16:28 GMT  · ver2 · SHA-256 84d08241c469387247e9d4411b412379a882af60270e4627380868aa78a6b031

- [172880_SE_15_Checklist.xlsx](https://drive.google.com/file/d/1IRPuATtamUdS5WxBxqBsI-0sEDcFh0p3/view) · 15.xlsx 200 36367 Thu, 24 Dec 2026 19:09:43 GMT  · Checklist, Commits & PRs, Thành viên & Đóng góp · SHA-256 b59df3c27c6e07226d10d2de1cb7bdd372725f3729f94c3aeae485a5473d3d0c

SE_15 có một checklist. Dùng tab Checklist, kiểm thêm Commits & PRs và Thành viên & Đóng góp. Không có Product Vision trong bảng, đọc tệp riêng trong kho. SE_08 chọn ver2 trong Checklistv2 vì có ghi Update dòng 56, liên kết Prototype và trùng bảng ver2 trong workbook nhiều tab. Dùng lại tab lịch sử PR và thành viên từ tệp nhiều tab. Giá trị thay đổi so với ver1 tại dòng 4, 6, 56, 57. So cùng cột và địa chỉ, giữ nguyên link bổ sung.

## Mốc Git

### SE_15 · [kho](https://github.com/love2206nm/IT3180_Project) · nhánh main

| Commit | Giờ tác giả | Giờ commit | Diễn giải |
| --- | --- | --- | --- |
| [60934bb0cfc53e2685d0ebe272287415ff9a02ff](https://github.com/love2206nm/IT3180_Project/commit/60934bb0cfc53e2685d0ebe272287415ff9a02ff) | 2026-11-13T19:34:20+07:00 | 2026-11-13T19:34:20+07:00 | feat(ui): fix leading zero numeric inputs and synchronize public UI with KiotViet design system |
| [ad74a5464527416bf41b5b3927b03788289efa19](https://github.com/love2206nm/IT3180_Project/commit/ad74a5464527416bf41b5b3927b03788289efa19) | 2026-11-16T19:57:00+07:00 | 2026-11-16T19:57:00+07:00 | fix(auth): preserve KiotHeader and authenticated session when accessing tracking and home pages |
| [b9b6ab02392613e25ef9546b702e2fadfe9f1db6](https://github.com/love2206nm/IT3180_Project/commit/b9b6ab02392613e25ef9546b702e2fadfe9f1db6) | 2026-11-14T19:36:36+07:00 | 2026-11-14T19:36:36+07:00 | fix(auth): remove mock demo account buttons from login page for production cleanliness |
| [12d92332f5b4ca3a81aa4ec738b539dc47972949](https://github.com/love2206nm/IT3180_Project/commit/12d92332f5b4ca3a81aa4ec738b539dc47972949) | 2026-11-30T19:01:39+07:00 | 2026-11-30T19:01:39+07:00 | Merge pull request #13 from love2206nm/sprint3/final-submission |
| [6bdae0fe6ba4d942f62d9a40f83bdd745c937789](https://github.com/love2206nm/IT3180_Project/commit/6bdae0fe6ba4d942f62d9a40f83bdd745c937789) | 2026-12-14T21:36:28+07:00 | 2026-12-14T21:36:28+07:00 | docs: them prototype |
| [124159d3c20c32dbb40adfafe7fddf1a668d56c0](https://github.com/love2206nm/IT3180_Project/commit/124159d3c20c32dbb40adfafe7fddf1a668d56c0) | 2026-12-14T23:24:17+07:00 | 2026-12-14T23:24:17+07:00 | feat: add Strategy and Observer patterns |
| [d6f3af68643c34ee9f697c58c4248b593ebc7238](https://github.com/love2206nm/IT3180_Project/commit/d6f3af68643c34ee9f697c58c4248b593ebc7238) | 2026-12-15T00:08:33+07:00 | 2026-12-15T00:08:33+07:00 | docs: add DeliveryHub product vision |


Bản chạy tại d6f3af68643c34ee9f697c58c4248b593ebc7238 · cây 1b14f833fc885c96580d48e3975d07379431eee6 · bản lưu sources/original15.zip SHA-256 0bdcbc99785ef0aee45b5b311ccbbf878327071ab6e696cd561d3ba546f20a17.

[CI 58](https://github.com/love2206nm/IT3180_Project/actions/runs/49334315125) và bản chạy chênh docs/product-vision.md. [Demo công khai](https://it3180-project.onrender.com/) trả trang DeliveryHub nhưng chưa xác nhận SHA. Chỉ thử giao dịch trên 127.0.0.1:46568.

| Tài liệu trên snapshot cố định | Lần thay đổi cuối tại snapshot |
| --- | --- |
| [README.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/README.md) | d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1 2026-11-28T18:45:56+07:00 |
| [docs/architecture/design-patterns.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/architecture/design-patterns.md) | 124159d3c20c32dbb40adfafe7fddf1a668d56c0 2026-12-14T23:24:17+07:00 |
| [docs/presentation/Sprint2_DeliveryHub_Report.pptx](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/presentation/Sprint2_DeliveryHub_Report.pptx) | d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1 2026-11-28T18:45:56+07:00 |
| [docs/presentation/Sprint3_Final_DeliveryHub_Report.pptx](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/presentation/Sprint3_Final_DeliveryHub_Report.pptx) | 650d1e88781126b7ee93a91351348f60f71e9deb 2026-11-29T18:57:38+07:00 |
| [docs/product-vision.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/product-vision.md) | d6f3af68643c34ee9f697c58c4248b593ebc7238 2026-12-15T00:08:33+07:00 |
| [docs/prototype-wireframe.html](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/prototype-wireframe.html) | 6bdae0fe6ba4d942f62d9a40f83bdd745c937789 2026-12-14T21:36:28+07:00 |
| [docs/specs/F01-auth-and-profile.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/F01-auth-and-profile.md) | 1c12f1734fca397d3f6dfc7d66821c8ab3b48128 2026-11-26T21:40:58+07:00 |
| [docs/specs/F02-staff-and-zone.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/F02-staff-and-zone.md) | 1c12f1734fca397d3f6dfc7d66821c8ab3b48128 2026-11-26T21:40:58+07:00 |
| [docs/specs/F03-order-management.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/F03-order-management.md) | 1c12f1734fca397d3f6dfc7d66821c8ab3b48128 2026-11-26T21:40:58+07:00 |
| [docs/specs/F04-shipment-operations.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/F04-shipment-operations.md) | 1c12f1734fca397d3f6dfc7d66821c8ab3b48128 2026-11-26T21:40:58+07:00 |
| [docs/specs/F05-cod-and-reporting.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/F05-cod-and-reporting.md) | 1c12f1734fca397d3f6dfc7d66821c8ab3b48128 2026-11-26T21:40:58+07:00 |
| [docs/specs/F06-public-tracking.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/F06-public-tracking.md) | 1c12f1734fca397d3f6dfc7d66821c8ab3b48128 2026-11-26T21:40:58+07:00 |
| [docs/specs/F07-hub-and-zone.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/F07-hub-and-zone.md) | d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1 2026-11-28T18:45:56+07:00 |
| [docs/specs/README.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/README.md) | d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1 2026-11-28T18:45:56+07:00 |
| [docs/specs/traceability-matrix.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/specs/traceability-matrix.md) | d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1 2026-11-28T18:45:56+07:00 |
| [docs/system/actions_and_app_interactions.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/system/actions_and_app_interactions.md) | 05b801b14151fb530a53aa64e2e2037e2dee72ea 2026-10-30T10:30:42+07:00 |
| [docs/system/architecture_design.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/system/architecture_design.md) | 1c12f1734fca397d3f6dfc7d66821c8ab3b48128 2026-11-26T21:40:58+07:00 |
| [docs/system/database_design.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/system/database_design.md) | 1c12f1734fca397d3f6dfc7d66821c8ab3b48128 2026-11-26T21:40:58+07:00 |
| [docs/system/deployment_and_cost_estimation.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/system/deployment_and_cost_estimation.md) | 6282f6fb7250ad6c0beb1657ab65e02fecfb82d3 2026-10-30T13:33:57+07:00 |
| [docs/system/use_cases.md](https://github.com/love2206nm/IT3180_Project/blob/d6f3af68643c34ee9f697c58c4248b593ebc7238/docs/system/use_cases.md) | 1c12f1734fca397d3f6dfc7d66821c8ab3b48128 2026-11-26T21:40:58+07:00 |


Danh sách ref lúc tải

~~~
d6f3af68643c34ee9f697c58c4248b593ebc7238	HEAD
1c12f1734fca397d3f6dfc7d66821c8ab3b48128	refs/heads/change_ui
806afb5b19d2d48f7304d545682fc0915d2b807d	refs/heads/complete_application_fix_security_database
aef1c992ed6acf607ab8fae51388ad925386a332	refs/heads/finish_all_optimized
0608999fa48b44067b66a87bea2b68fa0d1b6a37	refs/heads/finish_domain_infra_database
d6f3af68643c34ee9f697c58c4248b593ebc7238	refs/heads/main
650d1e88781126b7ee93a91351348f60f71e9deb	refs/heads/sprint3/final-submission

~~~

### SE_08 · [kho](https://github.com/DevVoid-echoi/group_8_software_engineering) · nhánh main

| Commit | Giờ tác giả | Giờ commit | Diễn giải |
| --- | --- | --- | --- |
| [2326ba2768692a3fdc0c0c5ab5f072ad6d9eaa77](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/2326ba2768692a3fdc0c0c5ab5f072ad6d9eaa77) | 2026-12-11T20:15:30+07:00 | 2026-12-11T20:15:30+07:00 | Merge pull request #14 from DevVoid-echoi/docs/increment |
| [edff6712e8b6f9d1df89767bd6beb425b2ae650b](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/edff6712e8b6f9d1df89767bd6beb425b2ae650b) | 2026-12-14T14:20:43+07:00 | 2026-12-14T14:20:43+07:00 | Merge pull request #18 from DevVoid-echoi/fix/checklist9 |
| [7d7f8cc28f8c2706cb313f2f2cfcf9a51ddad5ec](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/7d7f8cc28f8c2706cb313f2f2cfcf9a51ddad5ec) | 2026-12-14T18:08:42+07:00 | 2026-12-14T18:08:42+07:00 | docs(test): đóng BUG-01, 02, 03 sau khi merge PR #18, thêm bảng điền mục 9 checklist |
| [2f6260ba6b6f9f1749ac702234a8c35f2227d2f0](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0) | 2026-12-14T21:09:15+07:00 | 2026-12-14T21:09:15+07:00 | Merge pull request #19 from tuanpham8c12-droid/main |
| [4bf6b48350af5ce057b59f1a189dbf1a50032d0a](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/4bf6b48350af5ce057b59f1a189dbf1a50032d0a) | 2026-12-26T17:46:11+07:00 | 2026-12-26T17:46:11+07:00 | Sửa bug hiện 12 thông báo |
| [bb662d04e9b9673e8765afcc195c103a25efaf49](https://github.com/DevVoid-echoi/group_8_software_engineering/commit/bb662d04e9b9673e8765afcc195c103a25efaf49) | 2026-12-26T20:50:40+07:00 | 2026-12-26T20:50:40+07:00 | Revert "Sửa bug hiện 12 thông báo" |


Bản chạy tại 2f6260ba6b6f9f1749ac702234a8c35f2227d2f0 · cây 4839d8f855401c9c89416670c826b624422eb663 · bản lưu sources/original08.zip SHA-256 7d04f0423e6cbd39e3a6f3bc335f6493ebe49c11a4dac688e1885ec3ced95606.

Tree tại bb662d0 là 4839d8f855401c9c89416670c826b624422eb663. Hai mốc cùng nội dung, có lần sửa rồi hoàn tác ở giữa. O43 chưa công bố demo trực tuyến. Dùng API/UI gốc 46569/46570. Bản sửa khảo sát tách riêng tại 3b9fe637d95f2ae58bb1ad945792b3fffb5094f8, 46571/46572, không phải V2.

| Tài liệu trên snapshot cố định | Lần thay đổi cuối tại snapshot |
| --- | --- |
| [README.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/README.md) | e530da90e9301535dcc34c36f812e94e1318e2d5 2026-12-11T19:59:45+07:00 |
| [database/README.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/database/README.md) | 457ce17a74b7252db0495a090e649e256196d52e 2026-12-10T17:13:02+07:00 |
| [database/init.sql](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/database/init.sql) | 457ce17a74b7252db0495a090e649e256196d52e 2026-12-10T17:13:02+07:00 |
| [database/migrations/sprint2.sql](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/database/migrations/sprint2.sql) | e818fdf8ca758a6db9cf782016f95a3192ad0e90 2026-11-29T23:18:51+07:00 |
| [database/migrations/sprint3.sql](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/database/migrations/sprint3.sql) | 54cc9abf1b2a8ec645b275f39ef8e4fb5d7781b7 2026-12-09T10:22:47+07:00 |
| [database/migrations/sprint3_reviews.sql](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/database/migrations/sprint3_reviews.sql) | 457ce17a74b7252db0495a090e649e256196d52e 2026-12-10T17:13:02+07:00 |
| [database/schema.sql](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/database/schema.sql) | 457ce17a74b7252db0495a090e649e256196d52e 2026-12-10T17:13:02+07:00 |
| [database/seed.sql](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/database/seed.sql) | 8fb159b5712b40a8c9c2a654742d04e5020a54f7 2026-11-15T18:56:33+07:00 |
| [docs/UML_diagrams/01-use-case-diagram.drawio](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/01-use-case-diagram.drawio) | 84f65a5d8062b1400d5e9a15416728ef52e10210 2026-12-12T13:50:16+07:00 |
| [docs/UML_diagrams/02-activity-diagram.drawio](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/02-activity-diagram.drawio) | 84f65a5d8062b1400d5e9a15416728ef52e10210 2026-12-12T13:50:16+07:00 |
| [docs/UML_diagrams/03-class-diagram.drawio](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/03-class-diagram.drawio) | 84f65a5d8062b1400d5e9a15416728ef52e10210 2026-12-12T13:50:16+07:00 |
| [docs/UML_diagrams/04-sequence-diagram.drawio](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/04-sequence-diagram.drawio) | 84f65a5d8062b1400d5e9a15416728ef52e10210 2026-12-12T13:50:16+07:00 |
| [docs/UML_diagrams/05-component-diagram.drawio](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/05-component-diagram.drawio) | 84f65a5d8062b1400d5e9a15416728ef52e10210 2026-12-12T13:50:16+07:00 |
| [docs/UML_diagrams/06-deployment-diagram.drawio](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/UML_diagrams/06-deployment-diagram.drawio) | 84f65a5d8062b1400d5e9a15416728ef52e10210 2026-12-12T13:50:16+07:00 |
| [docs/api-sprint2.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/api-sprint2.md) | e818fdf8ca758a6db9cf782016f95a3192ad0e90 2026-11-29T23:18:51+07:00 |
| [docs/api-sprint3-reviews.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/api-sprint3-reviews.md) | 7e6f392f3c411caef39be46d9c0a7b796373dde7 2026-12-10T19:45:58+07:00 |
| [docs/database_ERD/07-database-erd.drawio](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/database_ERD/07-database-erd.drawio) | 84f65a5d8062b1400d5e9a15416728ef52e10210 2026-12-12T13:50:16+07:00 |
| [docs/database_ERD/data-design.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/database_ERD/data-design.md) | 84f65a5d8062b1400d5e9a15416728ef52e10210 2026-12-12T13:50:16+07:00 |
| [docs/design_pattern/README.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/design_pattern/README.md) | b5adc3f15e9394e3f9fcc62217c85e34bd1b401a 2026-12-14T19:38:40+07:00 |
| [docs/design_pattern/design_pattern_nhom8.xlsx](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/design_pattern/design_pattern_nhom8.xlsx) | b5adc3f15e9394e3f9fcc62217c85e34bd1b401a 2026-12-14T19:38:40+07:00 |
| [docs/increment/README.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/README.md) | 31c457ba620506e9d9a25ff41899508d51d066f1 2026-12-11T20:10:55+07:00 |
| [docs/increment/database-and-accounts.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/database-and-accounts.md) | ab9aee7ae7b83f660c64ff93e47c3f49ad70f3e6 2026-12-11T19:54:45+07:00 |
| [docs/increment/demo.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/demo.md) | ab9aee7ae7b83f660c64ff93e47c3f49ad70f3e6 2026-12-11T19:54:45+07:00 |
| [docs/increment/deploy-environment.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/deploy-environment.md) | 31c457ba620506e9d9a25ff41899508d51d066f1 2026-12-11T20:10:55+07:00 |
| [docs/increment/deployment-guide.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/deployment-guide.md) | a6427d36a8f929708a0f2c349c1dad507e562c48 2026-12-11T19:58:29+07:00 |
| [docs/increment/source-and-build.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/source-and-build.md) | a6427d36a8f929708a0f2c349c1dad507e562c48 2026-12-11T19:58:29+07:00 |
| [docs/increment/traceability-matrix.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/docs/increment/traceability-matrix.md) | ab9aee7ae7b83f660c64ff93e47c3f49ad70f3e6 2026-12-11T19:54:45+07:00 |
| [tests/cases/01-ui-test-cases.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/cases/01-ui-test-cases.md) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/cases/02-system-test-cases.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/cases/02-system-test-cases.md) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/cases/03-integration-test-cases.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/cases/03-integration-test-cases.md) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/01-bug-report.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/01-bug-report.md) | 7d7f8cc28f8c2706cb313f2f2cfcf9a51ddad5ec 2026-12-14T18:08:42+07:00 |
| [tests/report/02-system-test-results.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/02-system-test-results.md) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/03-ui-test-results.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/03-ui-test-results.md) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/04-automated-suites.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/04-automated-suites.md) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/05-regression-checklist.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/05-regression-checklist.md) | 7d7f8cc28f8c2706cb313f2f2cfcf9a51ddad5ec 2026-12-14T18:08:42+07:00 |
| [tests/report/README.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/README.md) | 7d7f8cc28f8c2706cb313f2f2cfcf9a51ddad5ec 2026-12-14T18:08:42+07:00 |
| [tests/report/checklist9_nhom8.xlsx](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/checklist9_nhom8.xlsx) | 7d7f8cc28f8c2706cb313f2f2cfcf9a51ddad5ec 2026-12-14T18:08:42+07:00 |
| [tests/report/evidence/BUG-02-pytest-truoc-va-sau-khi-sua.log](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/BUG-02-pytest-truoc-va-sau-khi-sua.log) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/evidence/frontend-test-run.log](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/frontend-test-run.log) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/evidence/pytest-run.log](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/pytest-run.log) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/evidence/system-test-run.log](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/system-test-run.log) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/evidence/ui-regression-run.log](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/ui-regression-run.log) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/evidence/ui-scripts/README.md](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/ui-scripts/README.md) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/evidence/ui-scripts/make_admin.py](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/ui-scripts/make_admin.py) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/evidence/ui-scripts/make_token.py](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/ui-scripts/make_token.py) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/evidence/ui-scripts/serve_isolated.py](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/ui-scripts/serve_isolated.py) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/evidence/ui-scripts/ui_bug03.mjs](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/ui-scripts/ui_bug03.mjs) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/evidence/ui-scripts/ui_more.mjs](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/ui-scripts/ui_more.mjs) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |
| [tests/report/evidence/ui-scripts/ui_run.mjs](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/2f6260ba6b6f9f1749ac702234a8c35f2227d2f0/tests/report/evidence/ui-scripts/ui_run.mjs) | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d 2026-12-14T01:15:44+07:00 |


Danh sách ref lúc tải

~~~
bb662d04e9b9673e8765afcc195c103a25efaf49	HEAD
c3de1aa61804980e91aec753595df978be82ee95	refs/heads/chore/windows-start
09b7d639eb6e7666070341105ef5beea987dea2c	refs/heads/deploy
b5adc3f15e9394e3f9fcc62217c85e34bd1b401a	refs/heads/docs/checklist9-dong-loi
a882cb43b788edb2409128ae701ebca0e7e89720	refs/heads/docs/frontend-readme
31c457ba620506e9d9a25ff41899508d51d066f1	refs/heads/docs/increment
12e518e252fc0d7abe924bd5b7ee75ed4f23bc96	refs/heads/feat/admin
b65df0e46ce2e20c2e6b9dc7d0e5d8babc1af68e	refs/heads/feat/backend
ea33588ebc4caa60a21124710a5821644e25930a	refs/heads/feat/database
0aa040e16b1b395dfb92bb38ecf4d9546d303968	refs/heads/feat/fe-auth
3c3de70c3216b093d616f1b06effbc43f5b44b7a	refs/heads/feat/list_post
c31de31aab5e66969f34539ef4f352dad73395f3	refs/heads/feat/notifications
8d41cd6243d39b1f306209af2f88551f4e43fb28	refs/heads/feat/profile-posts
7e6f392f3c411caef39be46d9c0a7b796373dde7	refs/heads/feat/reviews
06b27502b8fd7e2e7699d5987a6f48a1dfb59b25	refs/heads/feat/sprint2-frontend
b63e03fa14a88597bd32ff6adeb7e8e5cac724de	refs/heads/feature12-danh-gia
bf9b238a6777cf3522422209c8bafbf403542f0e	refs/heads/fix/checklist9
bb662d04e9b9673e8765afcc195c103a25efaf49	refs/heads/main
19fe293464d4e501a6f4501521c49d309e87c913	refs/heads/test/system-test-plan

~~~

## Tài liệu ngoài Git và liên kết nhúng

Dấu giờ dưới đây theo phản hồi máy chủ, không mặc định là giờ tác giả. O2 và O5 xuất tài liệu không kèm revision đáng tin, ghi mã băm bản đọc riêng. Chrome Tiến Nam lúc 05:02 +07 ngày 27/12 từ chối SharePoint N3 và đòi đăng nhập Claude O54. PDF 13 trang trong kho là nguồn slide thay thế. Danh sách phiên bản báo lỗi xem hai báo cáo.

| Vị trí | Liên kết | HTTP hoặc đối chiếu Git | Revision hoặc dấu giờ nếu có |
| --- | --- | --- | --- |
| 15-0-N2 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/docs/specs) | GIT_PATH_OK | docs/specs |
| 15-0-N3 | [Mở](https://husteduvn.sharepoint.com/:x:/r/sites/20261-IT3180-172880-NhpmnCNPM/_layouts/15/doc2.aspx?sourcedoc=%7B12819F4B-BD60-4492-B525-F0EB619C4412%7D&file=Nh%C3%B3m%2015.xlsx&action=default&mobileredirect=true&wdOrigin=TEAMS-ASSIGN-CLIENT.ASSIGN-STUD-VIEW.STUD) | 200 | NOT PROVIDED |
| 15-0-N5 | [Mở](https://github.com/love2206nm/IT3180_Project/blob/main/docs/prototype-wireframe.html) | GIT_PATH_OK | docs/prototype-wireframe.html |
| 15-0-N7 | [Mở](https://github.com/love2206nm/IT3180_Project/blob/main/docs/system/use_cases.md) | GIT_PATH_OK | docs/system/use_cases.md |
| 15-0-N8 | [Mở](https://www.plantuml.com/plantuml/uml/bLLFRzn45B_xKpoLItAYY2XKv42TNJiDIJRfngdWj79jnnwjFLwyupGh50dK0mU4H2KkAAh8ia8LHH658Y5sXJXCrEzXFWblx9djnDukpINApipxy_lpdkyEcPknF8aDHbWSWEanSaBO2Dh43JCtWN-_-0uUyDzf25TFYjbJ0gV5x19Y_ZV-VZMc4F4Bl6i7CJa9iX7SonyQnh1FwC0LqSF8zTD715ySk_4mq6vSLUXp0s3JzVfXbkRKRwLnci4xzXtRj5lY9ity89EdwsiVhDtPD40qbwJKRuHPjhrksze3FVhsxVNrbiXvA23Bm_VMpVVNJ3oqg5-lOgUKTTm4ISc86njd24n46WOYGBP8Ik5M9-8_KZWX_3a5bXNJSGBlWjdUs-xSAf5zk8Lq4HZnvpbunVHP3WmVfOgyj9Z-wG591cd6ghCD32B7iD89Nxqe-VRvNqYVnr_2P_cec7r9zGmVhGAB0WehBVvo5IEneAFbJuhPENbJbQhErRVu4mz5jOa7OJ7z5V68E8KdvbElgjciXlLsecBs0waUL24qn6TyJC1qUlUEDgjQ0SeFApiH_uE6RnFRwbgcOxKtrDFxEV-PGS8dsDpqaag0_OX81w8xf_ye3UPHMtXF8n4Wcu4JVW5kxXC6SHhArgXFZerwYvBCsI_WOPTFT0shi25B1uQAbgeXCRhM6FXiX3q9Si-zijlJl9Z-n20aRhf0l5OaD7vCwsIOdPQrkrlH8M694VHJMQA9IhQt21HA_iAL169W2hvB8nZoiHULM9_Y7K6dvJ0eaMyeb6847aKa3fHjl0WpbLY02HamNjGHMUMTfm15ATuZOZASuxt160bgi9TlfEvIJELiszn6RdgcurXx1uxaQ8TWtGIpQL3XC2A3GP219uPALghFWluEQqu641UphnPwVujNirDIaQeeaN2Pclj7Ji_Ux_RQrkxs0wlxgUxMceeD-HgkR4er5r_tzfbndN3PwfnT1yD_yo0Y29MMYbPpzPgShRhA2ndv15sa9kvWlrsIYTlaQwI0NsuiUZN4lg65Jxs8NsBkq_8EXpbNpE9CuVt_iIhPjDetfbER9cdbSaGVOdOoJ-PSFQPXrMoCioqv4l32PXbb9pv133YWUXoJihdAlVsed3psMjGciyk0TotdgDlf7LYTzdPdIpRGGBeyHtE2TFFeDiB_v0fGkGs1rT7JAHinF1FKNjHwbFXklWZgvgcjbwhlvJmfVpJTWTYGCobROwUjQXk-T6if9Yrctm_gS9ODslm3FOWGeqnG9SnBOtZkt787rHDqaBWOfdpC0B-NDLZNT3-hbx-Fdvi95VPUIAUsAQilQ09Cx9Dg2vu6oRK-TNCVObFgRHzTUzwaeJdhCfcQPic73WVlElPsTyzgBpUolWErj78WrJo_iKhN-jXgELYauVIpnT_CweTKdKa56_98P39TzTSeT_5T_94dyNy0) | 200 | Fri, 18 Dec 2026 00:19:00 GMT |
| 15-0-O8 | [Mở](https://drive.google.com/drive/folders/1c5qk9Js6V52wkw8dEDt9VGSt9ON2pNhC) | 200 | NOT PROVIDED |
| 15-0-N9 | [Mở](https://www.plantuml.com/plantuml/svg/hLbVSzis37_tdRy3pqzgqsJT7dsxNbLPRhmbZizsibjVShH4srmaqIEfP5xNxpvG52LIVvoasqj24J-080028FrHICnbdYPeGXBwIFZnCjzCM8ff5YHOY0d5EuxJuK1IcH0RXCwHng42Y2faGhOIIOOutUqbYYadaQGi6mx40yqE633eWAC7l2ChUGIPYewpNK9iHAHa-b9okiabcKKiMz6_2Ne_7EnfJ1193_A8Kf9k21V3mN1GIaIZKgSm0uKf4IFqTJX0MXow5OJhRmJQqtYC12oGxT0_ACkLg6AG90QnppUpPq4v2CrmIWpEp1zWnIV6uqiizatQ5lZd7Jm4T4zQWlOi0-H2_PiN6XWAPmaGrAwMJ9bFpu97PIxq_AeO6meOGLwn7SryEKOJB8cpbJD4XG-kUYJUcp7QC129ivgqsjF3WV0EMhG7zn482IyZJvVAPe1vP3GsWFmGms8BphOq8PxP_3kzimOs9bZf07YlGUcRJrZqOCzzK_5WNAu2zHKUZrZSSagNSt4SSo94orMSFT8iQi5ZghuZsPn_mjnLgTQaxVK6mBWPTcXx-QGN-qpORtJjkbcsPHw5FtrcDddX2sZxtq_OQxtn7UQDYOWuFQZ4r8auGocMqPu8NtlQCskyAwIwfdLCSSFZrsKPoI5t0JqeThkslYexv9oJJ5w-91s12dINaRWyhiyp29A1mbtPI5CMlUb7q_tkem1PdQYGw19iQFsY3Q8INWvgZwSa4-0y82rqwfzKKrRu-2dBCuYBQrZXMEcjJ0FgJ0bfK0xu24BafwEIMWuRj5Lvx1RsPyDH1bE4Wek8ouC2fKtLC02v8P_Yl_f86PD4z0HhX3C87DY-2kWryw2exqYfHrSodz8C9uhSbIKu-JE7gYs2cqa7DSNymUSSTX7xAYIzVKV6rr6uPgPe21ED3PmILkOE4dlWi80b2VG3f0c4W81QEeNog9Oj3EHjuIldP4cmO5c7u2MHESyM4ALWCAyN00itQ63DY2GUxnAi4-AoZCyYCKBMFuY-p6Z509JUr-G5fZXFPCSNTIUGrzaf8GTE7YdBHKV8DYH1RJyHruul-aeQPsmxI-6itlAa1mF57Eka730m08Gf17rJ4pW8FUmH-4og2D7zJSiR4D8h8g6JLMVtDSuG5LVGKPHEbp7HcuhhKv-1LLwGh2MJE0bwybf1B7mZ0arkw56wpp62wyR-76DC4FVsZjP1Q-MRW6LRobDzr9hjewPvbH5QH_yFo0Wr-Hrg7Sn-7q-8XCZyFu-TdQGi1u0AtvoBo1rESe9kDafvznfYb_XQiqU5TmDBMGx4q28pahRbTYGZlCpXxRxX344UnudmcDmJVg9ZiNlCbwbZ6lU6Ff9TO_40lKV1fBHosL-eJrdhQrr02Y6lwkvw6iBk_bmPKaw1tVHwtwjugnEfj_14r6tuCrnjcwSo8TbExeFM_1EDkwRtXQ3clAfPIPGd40ntBCbJehR_MxMcsf4BXnr_eac2DmdfWpbRA-AytWvEknACRd-YOzDyS5kgR6Tbh3CayetgVcKtbOelXBEEZD7l3aNTCWwz-zryulhHpH5MSVbQNu_XpI1NsRtX8PRjEWXdHPYfLW4QBgEB2pWPDz-wtYqWKIgPKY1F7Wz4l2ap1m71rKtVgEnFhcTpFRoy_NH_xS_zp-6odbYj_UbKVwukPuk5ffM6g2IMrTx83DQpkr2FPtFxw-ec-3MSD2LKry_d1DXCTfTHiWNBq5zhyI1ZVG_ww_7DxVf-UhEyduHN86dvkvujlmp3r9zTXPDxVxqEhnThFRSCrxVB-VqYd4zcyy_sdE4A_7aGNbsrDrKr_qQx5GWnbbs6GQZMxc5ojtKxN_YpShbwj0odjo2mjMv7PJQ2d6q4D_FfR7aTLk9-2ODr9QwGMBnrZTvVNBmTeVFp3yNmnr7n7ZBM_Sfme3v6CFdp-Rc1EXTv5wW5M5XzqnqxrrDhuMvmwtuw76ZIg0DVzyrZKvTFAcFZzxOwps3BBhdJ8cxBU59k4ohgFVPOfSbHDJd3WKjIAxtjuIjxd35SBjL0z5YqcwSoQwdZnSK7wqNHcJAjeZAIchDUdlI2QjAv6zJJrdMwDMdGxeuLeBDJBRLIrh0xbx5-CjFg6LE11JenMWU5SfgniVCOOyDSATRBI3_8UUMmOQQ_6JUVEHnPhLvYRBrwsCZHJwEoF1UjFVgXUk10Ms8MhgFTCerT1SVLrQlf2CLWvBltZmQoZ2aRRpVBodFgVW5bK4gM8hOjeaebhUAr_WZcI0eDbFu2OQv-6u0BAbWRsD7cY6OJjAKaYOlx2bHBgAiereKp1OSb26Sny0YMF6e6u6VmAC8u_1HmCHo0suehpd3m4ORmgyTmy2y0) | 200 | Fri, 18 Dec 2026 00:19:00 GMT |
| 15-0-N10 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/05b801b14151fb530a53aa64e2e2037e2dee72ea) | GIT_COMMIT_OK | 05b801b14151fb530a53aa64e2e2037e2dee72ea |
| 15-0-N11 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/1c12f1734fca397d3f6dfc7d66821c8ab3b48128) | GIT_COMMIT_OK | 1c12f1734fca397d3f6dfc7d66821c8ab3b48128 |
| 15-0-N12 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/6282f6fb7250ad6c0beb1657ab65e02fecfb82d3) | GIT_COMMIT_OK | 6282f6fb7250ad6c0beb1657ab65e02fecfb82d3 |
| 15-0-N15 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1) | GIT_COMMIT_OK | d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1 |
| 15-0-N17 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/c3669a3084ed9f3b590546d4dccd03ee6223a362) | GIT_COMMIT_OK | c3669a3084ed9f3b590546d4dccd03ee6223a362 |
| 15-0-N18 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/806afb5b19d2d48f7304d545682fc0915d2b807d) | GIT_COMMIT_OK | 806afb5b19d2d48f7304d545682fc0915d2b807d |
| 15-0-N21 | [Mở](https://github.com/love2206nm/IT3180_Project/actions/runs/49334315125) | 200 | NOT PROVIDED |
| 15-0-O21 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/.github/workflows) | GIT_PATH_OK | .github/workflows |
| 15-0-P21 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/tests/domain) | GIT_PATH_OK | tests/domain |
| 15-0-Q21 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/tests/application) | GIT_PATH_OK | tests/application |
| 15-0-R21 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/tests/infrastructure) | GIT_PATH_OK | tests/infrastructure |
| 15-0-S21 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/tests/presentation) | GIT_PATH_OK | tests/presentation |
| 15-0-O23 | [Mở](https://it3180-project.onrender.com/api/health) | 200 | NOT PROVIDED |
| 15-0-N25 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/b61f27a5e3877b73d9ad3764438cc98619342324) | GIT_COMMIT_OK | b61f27a5e3877b73d9ad3764438cc98619342324 |
| 15-0-N26 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/src/domain/interface/repositories) | GIT_PATH_OK | src/domain/interface/repositories |
| 15-0-O26 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/src/infrastructure/database/repositories) | GIT_PATH_OK | src/infrastructure/database/repositories |
| 15-0-N27 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/src/domain/services) | GIT_PATH_OK | src/domain/services |
| 15-0-O27 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/src/application/use-cases/orders) | GIT_PATH_OK | src/application/use-cases/orders |
| 15-0-R27 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/src/domain/constants) | GIT_PATH_OK | src/domain/constants |
| 15-0-S27 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/docs/architecture) | GIT_PATH_OK | docs/architecture |
| 15-0-N28 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/src/presentation/observers) | GIT_PATH_OK | src/presentation/observers |
| 15-0-P28 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/src/presentation/actions) | GIT_PATH_OK | src/presentation/actions |
| 15-0-R28 | [Mở](https://github.com/love2206nm/IT3180_Project/tree/main/src/presentation/constants) | GIT_PATH_OK | src/presentation/constants |
| 15-0-N31 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/67565aaa55274deea8ccef86687abccab75d53f0) | GIT_COMMIT_OK | 67565aaa55274deea8ccef86687abccab75d53f0 |
| 15-0-N34 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/dd137f5f6d4335d1d500b2021105af2dfd8624e4) | GIT_COMMIT_OK | dd137f5f6d4335d1d500b2021105af2dfd8624e4 |
| 15-0-N35 | [Mở](https://github.com/love2206nm/IT3180_Project/blob/main/README.md) | GIT_PATH_OK | README.md |
| 15-0-O35 | [Mở](https://it3180-project.onrender.com/) | 200 | NOT PROVIDED |
| 15-0-N40 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/650d1e88781126b7ee93a91351348f60f71e9deb) | GIT_COMMIT_OK | 650d1e88781126b7ee93a91351348f60f71e9deb |
| 15-0-N51 | [Mở](https://drive.google.com/file/d/15QyKedVqdLAZiwbtxgarkjwiL62JewRI/view?usp=sharing) | 200 | Mon, 14 Dec 2026 16:04:09 GMT |
| 08v2-0-O2 | [Mở](https://docs.google.com/document/d/1XSuAznfPJUfdfYmYs39lQhrEvuxPIY0oW3ZP2LHQGwQ/edit?usp=sharing) | 200 | NOT PROVIDED |
| 08v2-0-O3 | [Mở](https://docs.google.com/spreadsheets/d/1om9H5-n4ej3u9YbRDGf1C-hcABfVa9bC/edit?usp=sharing&ouid=106617631821153232702&rtpof=true&sd=true) | 200 | Mon, 14 Dec 2026 10:38:53 GMT |
| 08v2-0-O4 | [Mở](https://docs.google.com/spreadsheets/d/1iioK575WmnmX-50lwyDLJyjeDtftz6Ya/edit?usp=sharing&ouid=106617631821153232702&rtpof=true&sd=true) | 200 | Mon, 14 Dec 2026 10:45:17 GMT |
| 08v2-0-O5 | [Mở](https://docs.google.com/document/d/1t_YVwbHfHuaf9hwXUjZ0N-Is505V5H1A1_HzmA3Pjbo/edit?usp=sharing) | 200 | NOT PROVIDED |
| 08v2-0-O6 | [Mở](https://docs.google.com/document/d/1gFlsWMSXqJJSj3JOpnHW78OSikk8OksU/edit?usp=drivesdk&ouid=106617631821153232702&rtpof=true&sd=true) | 200 | Mon, 21 Dec 2026 12:16:25 GMT |
| 08v2-0-O22 | [Mở](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/tests/report/README.md) | GIT_PATH_OK | tests/report/README.md |
| 08v2-0-O24 | [Mở](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/tests/report/01-bug-report.md) | GIT_PATH_OK | tests/report/01-bug-report.md |
| 08v2-0-O25 | [Mở](https://github.com/DevVoid-echoi/group_8_software_engineering/tree/main/tests/report/evidence) | GIT_PATH_OK | tests/report/evidence |
| 08v2-0-O26 | [Mở](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/tests/report/05-regression-checklist.md) | GIT_PATH_OK | tests/report/05-regression-checklist.md |
| 08v2-0-O27 | [Mở](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/main/docs/design_pattern/README.md) | GIT_PATH_OK | docs/design_pattern/README.md |
| 08v2-0-O54 | [Mở](https://claude.ai/chat/46afcaca-7ab4-4a8f-964e-3e2a5edb4737?artifact=619abfa1-155b-4539-9e2d-4f1bd7a3191e&frame_layout=expanded&frame_chat=away) | HTTP Error 403: Forbidden | Xem links.jsonl |
| 08v2-0-O55 | [Mở](https://drive.google.com/drive/folders/1l1Px6rEYsGlx0Ly0G81ZWSu6H4tLPvh1?usp=sharing) | 200 | NOT PROVIDED |
| 08v2-0-O56 | [Mở](https://drive.google.com/drive/folders/1WJPz1NxRJH2YAOg29XGVIWxlezDMiJ5h) | 200 | NOT PROVIDED |
| 08v2-0-O57 | [Mở](https://github.com/DevVoid-echoi/group_8_software_engineering) | 200 | NOT PROVIDED |
| 15-1-C3 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/086fb33784c222b937517efa028b8016c665037d) | GIT_COMMIT_OK | 086fb33784c222b937517efa028b8016c665037d |
| 15-1-G3 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/0608999fa48b44067b66a87bea2b68fa0d1b6a37) | GIT_COMMIT_OK | 0608999fa48b44067b66a87bea2b68fa0d1b6a37 |
| 15-1-C4 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/60b341861291269a106f06b7e7551224c48f866c) | GIT_COMMIT_OK | 60b341861291269a106f06b7e7551224c48f866c |
| 15-1-C5 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/788a4e9e018d89562e81d79bcd80bef68b73d366) | GIT_COMMIT_OK | 788a4e9e018d89562e81d79bcd80bef68b73d366 |
| 15-1-C6 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/a5d35133a87e0eb800db5f59a56130503302fa33) | GIT_COMMIT_OK | a5d35133a87e0eb800db5f59a56130503302fa33 |
| 15-1-C7 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/9116f157aaf1a382e3fbeea624564daf6dc58dc0) | GIT_COMMIT_OK | 9116f157aaf1a382e3fbeea624564daf6dc58dc0 |
| 15-1-G7 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/aef1c992ed6acf607ab8fae51388ad925386a332) | GIT_COMMIT_OK | aef1c992ed6acf607ab8fae51388ad925386a332 |
| 15-1-C8 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/a45b17a2135efe593b2032662d7c8c60cb61c2d3) | GIT_COMMIT_OK | a45b17a2135efe593b2032662d7c8c60cb61c2d3 |
| 15-1-G8 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/2b5c0481b67a6bcc72841e37131be4c7c6452b26) | GIT_COMMIT_OK | 2b5c0481b67a6bcc72841e37131be4c7c6452b26 |
| 15-1-C9 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/91efc270fef21c063e705a0b4b21fde05ce2baf6) | GIT_COMMIT_OK | 91efc270fef21c063e705a0b4b21fde05ce2baf6 |
| 15-1-G9 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/60934bb0cfc53e2685d0ebe272287415ff9a02ff) | GIT_COMMIT_OK | 60934bb0cfc53e2685d0ebe272287415ff9a02ff |
| 15-1-C10 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/3f8f71448274fad54e9b84f052d2c331c78ec4c1) | GIT_COMMIT_OK | 3f8f71448274fad54e9b84f052d2c331c78ec4c1 |
| 15-1-G10 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/ad74a5464527416bf41b5b3927b03788289efa19) | GIT_COMMIT_OK | ad74a5464527416bf41b5b3927b03788289efa19 |
| 15-1-C11 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/1f6daa1d20babe69f53b3d0ad8bcb9ebb26540b3) | GIT_COMMIT_OK | 1f6daa1d20babe69f53b3d0ad8bcb9ebb26540b3 |
| 15-1-C12 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/f44c85e3227cb50268a5d64ae0db783d5368dc35) | GIT_COMMIT_OK | f44c85e3227cb50268a5d64ae0db783d5368dc35 |
| 15-1-G12 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/94a4ba3a3aa281377bf16301e4b0c7960f550341) | GIT_COMMIT_OK | 94a4ba3a3aa281377bf16301e4b0c7960f550341 |
| 15-1-C13 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/9e597f8951a591941923593961544e66ad0cd226) | GIT_COMMIT_OK | 9e597f8951a591941923593961544e66ad0cd226 |
| 15-1-C14 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/78b26f4fedc8c32a5acb51cdeea641fd8369a7c4) | GIT_COMMIT_OK | 78b26f4fedc8c32a5acb51cdeea641fd8369a7c4 |
| 15-1-C15 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/12d92332f5b4ca3a81aa4ec738b539dc47972949) | GIT_COMMIT_OK | 12d92332f5b4ca3a81aa4ec738b539dc47972949 |
| 15-2-B2 | [Mở](https://github.com/love2206nm) | 200 | NOT PROVIDED |
| 15-2-B3 | [Mở](https://github.com/ducanh171306?fbclid=IwZXh0bgNhZW0CMTAAcGRvZgFicmlkETFnY0FyQWhkb1hJN25qU3Jpc3J0YwZhcHBfaWQQMjIyMDM5MTc4ODIwMDg5MgABH6ZUrWDMaPPmzGpLzKd2iQagxaI8Tdy03hz1mw3h1JSB9YJOOFpRM-LrYao7_aem_ikvjNLZmCAzWJUYXSY-O6w) | 200 | NOT PROVIDED |
| 15-2-B4 | [Mở](https://github.com/TienDatDao) | 200 | NOT PROVIDED |
| 15-2-B5 | [Mở](https://github.com/binhhoangsci) | 200 | NOT PROVIDED |
| 15-2-B6 | [Mở](https://l.facebook.com/l.php?u=https%3A%2F%2Fgithub.com%2Fnmts1603%3Ffbclid%3DIwZXh0bgNhZW0CMTAAcGRvZgFicmlkETExanJvUkVDbElWYTVhZzBlc3J0YwZhcHBfaWQQMjIyMDM5MTc4ODIwMDg5MgABH7YOTAqxNkeq5dasxjCjzlWDl1Hwm6Dzul39vyLcsGkrPGhGskgHtuT9ZJv5_aem_oQ5a0gfsj0tFnqzgf8PLmA&h=AUBEHEge3Z4Ca7TfolLcM8u6UeqBS2ukB49lezi-d-NsXQ4ewyNhcSJU6pnNGgV5bthOcAUcTWc9e5PQIvMiRybn71nVr1i3JnJx2JIrPyv_whCAPMueFbhC-Mhfy7Vwy7Vhij1ANevy9Hci3QKDuA) | 200 | NOT PROVIDED |
| 15-2-B7 | [Mở](https://github.com/Foworum) | 200 | NOT PROVIDED |
| 15-2-D7 | [Mở](https://github.com/love2206nm/IT3180_Project/commit/255b8c38d28bc3ddf4303a2f34913042ca74105f) | GIT_COMMIT_OK | 255b8c38d28bc3ddf4303a2f34913042ca74105f |
| 15-2-B8 | [Mở](https://github.com/thvietanh) | 200 | NOT PROVIDED |
| 15-2-B9 | [Mở](https://github.com/damgiahuy2006-del) | 200 | NOT PROVIDED |
| CI | [Mở](https://api.github.com/repos/love2206nm/IT3180_Project/actions/runs/49334315125) | 200 | NOT PROVIDED |
| PRs | [Mở](https://api.github.com/repos/DevVoid-echoi/group_8_software_engineering/pulls?state=all&per_page=100) | 200 | NOT PROVIDED |
| issues15 | [Mở](https://api.github.com/repos/love2206nm/IT3180_Project/issues?state=all&per_page=100) | 200 | NOT PROVIDED |
| issues08 | [Mở](https://api.github.com/repos/DevVoid-echoi/group_8_software_engineering/issues?state=all&per_page=100) | 200 | NOT PROVIDED |


- 08v2-0-O2.docx · SHA-256 d6b89da2bbc04ceb78c8af5c721e63f46e0f44b1b000d23b0a7e19da8e9c08da

- 08v2-0-O3.xlsx · SHA-256 d0ba56a629714812c13e8955f75bbb41afd7e179e604dc40a6389c0451c16fb2

- 08v2-0-O4.xlsx · SHA-256 2152b447acf65cd5489b199c1bb9f5c4dff24805dadf4c611402f300c67f3be1

- 08v2-0-O5.docx · SHA-256 71dfdbff8b5d81ef10abac71efcf412b14e0edffcafe63e40c3e9708503c9ba1

- 08v2-0-O6.docx · SHA-256 a620df73e724b7dc5e778645159c7662abc46cfd1f57a136d9664e127a856dfe

## Thay đổi checklist và commit rút gọn

08-0 so với 08v2-0 · giá trị · lệch A56, B56, B57, C6, D6, F6, G6, J4, J6, K6, N56, N6, O56, O57, O6

08-0 · công thức trùng.

08-0 so với 08v2-0 · link · lệch O56, O57, O6

08-1 · giá trị trùng.

08-1 · công thức trùng.

08-1 · link trùng.

### SE_15

| Mốc | Nguồn | Đối chiếu trong git rev-list --all |
| --- | --- | --- |
| 05b801b | 15-0!N10, 15-0!N15, 15-0!N16, 15-0!N17, 15-0!N32, 15-0!N37, 15-0!N38, 15-0!N39, 15-0!N40, 15-0!N41, 15-0!N42, 15-0!N43, 15-0!N46, 15-0!N48, 15-0!N49, 15-1!G5, 15-2!K2 | 05b801b14151fb530a53aa64e2e2037e2dee72ea |
| 1c12f17 | 15-0!N11, 15-0!N13, 15-0!N15, 15-0!N30, 15-0!N37, 15-0!N38, 15-0!N39, 15-0!N40, 15-0!N41, 15-0!N42, 15-0!N43, 15-0!N48, 15-1!G14, 15-2!K3 | 1c12f1734fca397d3f6dfc7d66821c8ab3b48128 |
| b61f27a | 15-0!N11, 15-0!N13, 15-0!N15, 15-0!N16, 15-0!N17, 15-0!N18, 15-0!N25, 15-0!N32, 15-0!N34, 15-0!N37, 15-0!N38, 15-0!N39, 15-0!N40, 15-0!N41, 15-0!N42, 15-0!N43, 15-0!N45, 15-0!N47, 15-0!N48, 15-0!N49, 15-1!G2, 15-2!K4 | b61f27a5e3877b73d9ad3764438cc98619342324 |
| 6282f6f | 15-0!N12, 15-0!N13, 15-0!N31, 15-0!N32, 15-0!N33, 15-0!N34, 15-0!N37, 15-0!N38, 15-0!N39, 15-0!N40, 15-0!N41, 15-0!N42, 15-0!N43, 15-0!N45, 15-0!N46, 15-0!N47, 15-0!N48, 15-1!G6, 15-2!K2 | 6282f6fb7250ad6c0beb1657ab65e02fecfb82d3 |
| d8e0ad2 | 15-0!N15, 15-0!N16, 15-0!N30, 15-0!N32, 15-0!N37, 15-0!N38, 15-0!N39, 15-0!N40, 15-0!N41, 15-0!N42, 15-0!N43, 15-0!N46, 15-0!N48, 15-0!N49, 15-0!N50, 15-1!G15, 15-2!K9 | d8e0ad2d3184dc5ec84ec835cb2d0670b3c835a1 |
| 806afb5 | 15-0!N15, 15-0!N18, 15-0!N19, 15-0!N32, 15-0!N37, 15-0!N38, 15-0!N39, 15-0!N40, 15-0!N41, 15-0!N42, 15-0!N43, 15-0!N49, 15-1!G4, 15-2!K2 | 806afb5b19d2d48f7304d545682fc0915d2b807d |
| c3669a3 | 15-0!N17, 15-0!N49, 15-1!G6, 15-2!K3 | c3669a3084ed9f3b590546d4dccd03ee6223a362 |
| 67565aa | 15-0!N31, 15-0!N33, 15-1!G13, 15-2!K6 | 67565aaa55274deea8ccef86687abccab75d53f0 |
| aef1c99 | 15-0!N31, 15-0!N33, 15-1!G7, 15-2!K4 | aef1c992ed6acf607ab8fae51388ad925386a332 |
| dd137f5 | 15-0!N32, 15-0!N34, 15-0!N37, 15-0!N38, 15-0!N39, 15-0!N43, 15-0!N45, 15-0!N46, 15-1!G11, 15-2!K8 | dd137f5f6d4335d1d500b2021105af2dfd8624e4 |
| ad74a54 | 15-0!N32, 15-0!N37, 15-0!N42, 15-0!N46, 15-1!G10, 15-2!K2 | ad74a5464527416bf41b5b3927b03788289efa19 |
| b9b6ab0 | 15-0!N32, 15-0!N37, 15-0!N46, 15-1!G9, 15-2!K7 | b9b6ab02392613e25ef9546b702e2fadfe9f1db6 |
| 60934bb | 15-0!N32, 15-0!N37, 15-0!N39, 15-0!N40, 15-0!N42, 15-0!N46, 15-1!G9, 15-2!K5 | 60934bb0cfc53e2685d0ebe272287415ff9a02ff |
| 2b5c048 | 15-0!N32, 15-0!N38, 15-0!N39, 15-0!N40, 15-0!N41, 15-0!N43, 15-0!N46, 15-1!G8, 15-2!K5 | 2b5c0481b67a6bcc72841e37131be4c7c6452b26 |
| 255b8c3 | 15-0!N32, 15-0!N43, 15-1!G5, 15-2!K7 | 255b8c38d28bc3ddf4303a2f34913042ca74105f |
| 94a4ba3 | 15-0!N33, 15-1!G12, 15-2!K6 | 94a4ba3a3aa281377bf16301e4b0c7960f550341 |
| 650d1e8 | 15-0!N40, 15-0!N41, 15-0!N43, 15-0!N48, 15-0!N50, 15-1!G15, 15-2!K3 | 650d1e88781126b7ee93a91351348f60f71e9deb |
| 086fb33 | 15-1!C3 | 086fb33784c222b937517efa028b8016c665037d |
| 60b3418 | 15-1!C4 | 60b341861291269a106f06b7e7551224c48f866c |
| 788a4e9 | 15-1!C5 | 788a4e9e018d89562e81d79bcd80bef68b73d366 |
| a5d3513 | 15-1!C6 | a5d35133a87e0eb800db5f59a56130503302fa33 |
| 9116f15 | 15-1!C7 | 9116f157aaf1a382e3fbeea624564daf6dc58dc0 |
| a45b17a | 15-1!C8 | a45b17a2135efe593b2032662d7c8c60cb61c2d3 |
| 91efc27 | 15-1!C9 | 91efc270fef21c063e705a0b4b21fde05ce2baf6 |
| 3f8f714 | 15-1!C10 | 3f8f71448274fad54e9b84f052d2c331c78ec4c1 |
| 1f6daa1 | 15-1!C11 | 1f6daa1d20babe69f53b3d0ad8bcb9ebb26540b3 |
| f44c85e | 15-1!C12 | f44c85e3227cb50268a5d64ae0db783d5368dc35 |
| 9e597f8 | 15-1!C13 | 9e597f8951a591941923593961544e66ad0cd226 |
| 78b26f4 | 15-1!C14 | 78b26f4fedc8c32a5acb51cdeea641fd8369a7c4 |
| 12d9233 | 15-1!C15 | 12d92332f5b4ca3a81aa4ec738b539dc47972949 |


### SE_08

| Mốc | Nguồn | Đối chiếu trong git rev-list --all |
| --- | --- | --- |
| 570f207 | 08-0!O6, 08-0!O50, 08-1!O50, 08-2!G3, 08-3!K2, 08v2-0!O50 | 570f20792698f9c9a8d868faa62208381a8df659 |
| bda0983 | 08-0!O6, 08-0!O50, 08-0!O53, 08-1!O50, 08-1!O53, 08-2!G12, 08-3!K5, 08v2-0!O50, 08v2-0!O53 | bda0983b737993cf100ba8cd157596743f578c3a |
| 2bd16c6 | 08-0!O6, 08-0!O50, 08-0!O52, 08-1!O50, 08-1!O52, 08-2!G13, 08-3!K5, 08v2-0!O50, 08v2-0!O52 | 2bd16c6b4d4114b136f4858ba16345456fa03e34 |
| 12e518e | 08-0!O6, 08-0!O50, 08-1!O50, 08-2!G5, 08-3!K2, 08v2-0!O50 | 12e518e252fc0d7abe924bd5b7ee75ed4f23bc96 |
| 7f61eb8 | 08-0!O6, 08-0!O50, 08-1!O50, 08-2!G7, 08v2-0!O50 | 7f61eb8066cdde1c3995c1e7066345bf2f06634d |
| 84f65a5 | 08-0!O7, 08-0!O8, 08-0!O9, 08-0!O10, 08-0!O11, 08-0!O12, 08-0!O13, 08-0!O14, 08-0!O52, 08-1!O7, 08-1!O8, 08-1!O9, 08-1!O10, 08-1!O11, 08-1!O12, 08-1!O13, 08-1!O14, 08-1!O52, 08-2!C11, 08-2!G11, 08-3!K4, 08v2-0!O7, 08v2-0!O8, 08v2-0!O9, 08v2-0!O10, 08v2-0!O11, 08v2-0!O12, 08v2-0!O13, 08v2-0!O14, 08v2-0!O52 | 84f65a5d8062b1400d5e9a15416728ef52e10210 |
| fae56d7 | 08-0!O23, 08-0!O25, 08-1!O23, 08-1!O25, 08v2-0!O23, 08v2-0!O25 | fae56d79f3e243c4ff4971bce0e205d33bb06046 |
| 14e1364 | 08-0!O23, 08-0!O25, 08-1!O23, 08-1!O25, 08v2-0!O23, 08v2-0!O25 | 14e1364b2a50e9d073e3bee2a5bf2b5c0b450ffb |
| e8850ee | 08-0!O23, 08-1!O23, 08v2-0!O23 | e8850eed2c3d76d2d13b084bfb098a5875a943a8 |
| 27dae16 | 08-0!O23, 08-1!O23, 08-2!G8, 08v2-0!O23 | 27dae16e62084d8c68ef43b139219534762cb36b |
| 6d3fb41 | 08-0!O23, 08-0!O24, 08-0!O25, 08-0!O26, 08-1!O23, 08-1!O24, 08-1!O25, 08-1!O26, 08v2-0!O23, 08v2-0!O24, 08v2-0!O25, 08v2-0!O26 | 6d3fb41cb3f63eee1e9c5d584b9a32c62d99399d |
| bf9b238 | 08-0!O23, 08-0!O26, 08-1!O23, 08-1!O26, 08v2-0!O23, 08v2-0!O26 | bf9b238a6777cf3522422209c8bafbf403542f0e |
| 7fa23bd | 08-0!O24, 08-1!O24, 08v2-0!O24 | 7fa23bd4495a44c335a6aa8baa51878671628407 |
| a93b0ed | 08-0!O24, 08-1!O24, 08v2-0!O24 | a93b0edb8259510ae9c42410f80c16b14abefc0c |
| 3b33a17 | 08-0!O24, 08-1!O24, 08v2-0!O24 | 3b33a179d2ffb353064108f42b57a1664726fe3f |
| 405671e | 08-0!O24, 08-1!O24, 08v2-0!O24 | 405671e7a388e0d25ae00a53710ac5ae84179ba2 |
| 185079c | 08-0!O26, 08-1!O26, 08v2-0!O26 | 185079c9b02712880fef20b936732c9a4b13892d |
| 19fe293 | 08-0!O26, 08-1!O26, 08-2!G9, 08v2-0!O26 | 19fe293464d4e501a6f4501521c49d309e87c913 |
| 1a967d3 | 08-0!N37, 08-1!N37, 08-2!C7, 08v2-0!N37 | 1a967d386371d3c49faac2393b1405d83574bbca |
| ab9aee7 | 08-0!O37, 08-0!O38, 08-0!O39, 08-0!O40, 08-0!O41, 08-0!O42, 08-0!O43, 08-0!O52, 08-1!O37, 08-1!O38, 08-1!O39, 08-1!O40, 08-1!O41, 08-1!O42, 08-1!O43, 08-1!O52, 08-2!G6, 08-3!K2, 08v2-0!O37, 08v2-0!O38, 08v2-0!O39, 08v2-0!O40, 08v2-0!O41, 08v2-0!O42, 08v2-0!O43, 08v2-0!O52 | ab9aee7ae7b83f660c64ff93e47c3f49ad70f3e6 |
| a6427d3 | 08-0!O37, 08-0!O39, 08-0!O40, 08-1!O37, 08-1!O39, 08-1!O40, 08-2!G6, 08-3!K2, 08v2-0!O37, 08v2-0!O39, 08v2-0!O40 | a6427d36a8f929708a0f2c349c1dad507e562c48 |
| e530da9 | 08-0!O37, 08-0!O39, 08-1!O37, 08-1!O39, 08-2!G6, 08-3!K2, 08v2-0!O37, 08v2-0!O39 | e530da90e9301535dcc34c36f812e94e1318e2d5 |
| 31c457b | 08-0!O37, 08-0!O41, 08-1!O37, 08-1!O41, 08-2!G6, 08-3!K2, 08v2-0!O37, 08v2-0!O41 | 31c457ba620506e9d9a25ff41899508d51d066f1 |
| 2326ba2 | 08-0!O37, 08-1!O37, 08-2!C6, 08v2-0!O37 | 2326ba2768692a3fdc0c0c5ab5f072ad6d9eaa77 |
| 17c3697 | 08-0!O49, 08-0!O53, 08-1!O49, 08-1!O53, 08-2!G16, 08-3!K6, 08v2-0!O49, 08v2-0!O53 | 17c369715574b0fc82bc46395d2413fa52ff58ca |
| e818fdf | 08-0!O49, 08-0!O51, 08-0!O52, 08-0!O53, 08-1!O49, 08-1!O51, 08-1!O52, 08-1!O53, 08-2!G18, 08-3!K6, 08v2-0!O49, 08v2-0!O51, 08v2-0!O52, 08v2-0!O53 | e818fdf8ca758a6db9cf782016f95a3192ad0e90 |
| c31de31 | 08-0!O49, 08-0!O51, 08-1!O49, 08-1!O51, 08-2!G20, 08-3!K7, 08v2-0!O49, 08v2-0!O51 | c31de31aab5e66969f34539ef4f352dad73395f3 |
| 13869a1 | 08-0!O49, 08-0!O53, 08-1!O49, 08-1!O53, 08-2!G5, 08-3!K2, 08v2-0!O49, 08v2-0!O53 | 13869a1cc751d1ac991b733d98d2b86eefb95b81 |
| 22e2746 | 08-0!O49, 08-1!O49, 08-2!G7, 08v2-0!O49 | 22e2746c8ab62ddcba4859808f33e12569c28ac9 |
| ea33588 | 08-0!O51, 08-1!O51, 08-2!G10, 08-3!K4, 08v2-0!O51 | ea33588ebc4caa60a21124710a5821644e25930a |
| 54cc9ab | 08-0!O51, 08-1!O51, 08-2!G5, 08-3!K2, 08v2-0!O51 | 54cc9abf1b2a8ec645b275f39ef8e4fb5d7781b7 |
| 457ce17 | 08-0!O51, 08-1!O51, 08-2!G7, 08v2-0!O51 | 457ce17a74b7252db0495a090e649e256196d52e |
| 0aa040e | 08-0!O52, 08-1!O52, 08-2!G3, 08-3!K2, 08-3!K2, 08v2-0!O52 | 0aa040e16b1b395dfb92bb38ecf4d9546d303968 |
| 235ed5f | 08-0!O52, 08-1!O52, 08v2-0!O52 | 235ed5f6aec79e01e636d24b209b66b53fe2fe6f |
| 3b768d4 | 08-0!O52, 08-1!O52, 08-2!G8, 08v2-0!O52 | 3b768d453a3aa8490c3c795bb95868aec174abf2 |
| 6e41cb1 | 08-0!O53, 08-1!O53, 08v2-0!O53 | 6e41cb1fcc6f4320600c2466d55461a9dc3f4346 |
| 9da83ae | 08-0!O53, 08-1!O53, 08v2-0!O53 | 9da83aec87cdade144dfead1e039f3aa496ecc21 |
| 7f791f7 | 08-2!C2, 08-2!G2, 08-3!K2 | 7f791f76a373096e3245ee36614a5eca9efca8db |
| 0199d90 | 08-2!C3 | 0199d907adaab5ff2589b5b592e48903df35d7f0 |
| 202222f | 08-2!G3, 08-3!K2 | 202222f6562f9aea3702512c4417ad3c0e6e4a75 |
| 9dd26ea | 08-2!G3, 08-3!K2 | 9dd26ea6c7a1a5e4a724adf317194a032cae76d1 |
| c8542c0 | 08-2!C4 | c8542c0d41868c2fdcbf8571c7056475a49712de |
| a882cb4 | 08-2!G4, 08-3!K2 | a882cb43b788edb2409128ae701ebca0e7e89720 |
| 3b47dea | 08-2!C5 | 3b47deab7dfd2d5d5e94f5a4cd0a34ffcd63803a |
| eea325a | 08-2!G5, 08-3!K2 | eea325aac7089e391a5a2952081f6562c2674119 |
| 54a6082 | 08-2!G5, 08-3!K2 | 54a6082bebc9efa11aaee0f311369ae763f4fd5a |
| 01d7fb1 | 08-2!G5, 08-3!K2 | 01d7fb1435920597fddaa5d5937608ad6a49adf4 |
| f1fc6da | 08-2!G7 | f1fc6da8307aef25a5fe773026b3709d04031c0f |
| 5bbda01 | 08-2!C8 | 5bbda0199deec192390c9167cf0d4a0c82c91ae7 |
| 604a9cb | 08-2!G8 | 604a9cb084b06c2ae115858b91309bb94d64836c |
| 137c3fb | 08-2!G8 | 137c3fbc4ffdb6d909ea06912db0f1eebba4b459 |
| db7f9e9 | 08-2!C9 | db7f9e9e3039b2fc0e14fc7c1779ef6161e79549 |
| 1859a45 | 08-2!C10 | 1859a458dfc34da4804301b6f9d32d9319946c14 |
| 51a3a15 | 08-2!C12 | 51a3a1584e3aae6f2d7fe84d4fb84187b6c8f5e6 |
| 3b5e0a8 | 08-2!G12, 08-3!K5 | 3b5e0a83e764a511fd7c1770902fc2b2b961376f |
| 71ab91f | 08-2!G12 | 71ab91f192475fe7c812db5999d57966a81237f8 |
| 8d6493a | 08-2!C13 | 8d6493ac47c1a22ebefd64649019ef6406511391 |
| b4313f4 | 08-2!G13, 08-3!K5 | b4313f4a1e878ef4a7a8212dda60777c2ec2f118 |
| 06b2750 | 08-2!G13 | 06b27502b8fd7e2e7699d5987a6f48a1dfb59b25 |
| 22e9f51 | 08-2!C14 | 22e9f5174e85d126d66135cd51e496514ee54c37 |
| d5f56e0 | 08-2!G14, 08-3!K5 | d5f56e0bc55083e278700784fd6f24a6364a5848 |
| 8d41cd6 | 08-2!G14, 08-3!K5 | 8d41cd6243d39b1f306209af2f88551f4e43fb28 |
| ac8ea0f | 08-2!C15 | ac8ea0f6edeea9443b120e819f7c26d489cbbe0c |
| b65df0e | 08-2!G15, 08-3!K5 | b65df0e46ce2e20c2e6b9dc7d0e5d8babc1af68e |
| 4dcee80 | 08-2!C16 | 4dcee80f2ef576b9532b1190d9a0c2efc56afc01 |
| 8fb159b | 08-2!G16, 08-3!K6 | 8fb159b5712b40a8c9c2a654742d04e5020a54f7 |
| ee610a5 | 08-2!C17 | ee610a5541065200ae962f4f9a14f006961ae45d |
| c3de1aa | 08-2!G17, 08-3!K6 | c3de1aa61804980e91aec753595df978be82ee95 |
| 03ad3e7 | 08-2!C18 | 03ad3e7edd8a03d802f11e8cd89e8f09902be0b7 |
| 89a2ca1 | 08-2!G18 | 89a2ca1b6deb3512f9e89e95f5e2212fc685ace3 |
| 0368feb | 08-2!C19, 08-2!G19, 08-3!K7 | 0368febaf96faf5ff79030ac38180d681894c38c |
| 12653ce | 08-2!C20 | 12653ce9338af0d3b703cf062359a8975d3e4f95 |



## Căn cứ bổ sung ngày 27/12/2026

2026-12-27T13:03:03+07:00 · Giờ Việt Nam. Nội dung dưới đây bổ sung cho lượt đầu. Các trạng thái truy cập mới nhất có trong RESOLVED_ASSIGNMENT.md.

Đối chiếu bảng lớp trực tuyến và 10 thông báo trong COURSE_RECHECK_202416568.md. Hạn sản phẩm nhóm là 23:59 ngày 14/12, hạn RR là 23:59 ngày 27/12. Bảng lớp lúc 12:04–12:06 chưa điền J14 và J18. Thông báo sửa checklist ngày 21/12 nêu cách đánh dấu thay đổi tài liệu, không chỉ định commit bàn giao.

Kiểm lại 12 điểm truy cập lúc 12:41:53–12:41:57, xem recheck-R47.json. Ba checklist và hướng dẫn giảng viên khớp SHA-256 lượt đầu. Hai bản xuất Excel của mẫu Google khớp INPUT về giá trị, biểu thức, liên kết, vùng gộp và danh sách chọn ở 7 trang. Không dùng sai khác nhị phân của ZIP để suy ra khác nội dung. Không thấy tag hay thay đổi đầu nhánh.

### GitHub Actions và mốc chạy

deploy-R48.json lưu 9 truy vấn công khai, 61 lần chạy SE_15 và 28 lần SE_08. jobs-R50.json xác minh chi tiết sáu lần chạy và bốn PR. Hai kho đều trả danh sách deployments trống ở lượt tra. Ngày và giờ dưới đây là thời điểm tạo và cập nhật của GitHub Actions.

| Nhóm | Tác vụ và nhánh | Full SHA | Tạo | Cập nhật | Kết quả |
| --- | --- | --- | --- | --- | --- |
| SE_15 | [CI58 · main](https://github.com/love2206nm/IT3180_Project/actions/runs/49334315125) | 124159d3c20c32dbb40adfafe7fddf1a668d56c0 | 14/12/2026 23:24:30 | 14/12/2026 23:25:17 | success |
| SE_15 | [CI59 · main](https://github.com/love2206nm/IT3180_Project/actions/runs/49344320816) | d6f3af68643c34ee9f697c58c4248b593ebc7238 | 15/12/2026 00:10:42 | 15/12/2026 00:11:33 | success |
| SE_08 | [CI24 · main](https://github.com/DevVoid-echoi/group_8_software_engineering/actions/runs/49305298754) | 2f6260ba6b6f9f1749ac702234a8c35f2227d2f0 | 14/12/2026 21:09:18 | 14/12/2026 21:11:22 | success |
| SE_08 | [CI25 · deploy](https://github.com/DevVoid-echoi/group_8_software_engineering/actions/runs/49309606395) | 09b7d639eb6e7666070341105ef5beea987dea2c | 14/12/2026 21:30:07 | 14/12/2026 21:32:08 | success |
| SE_08 | [CD1 · deploy](https://github.com/DevVoid-echoi/group_8_software_engineering/actions/runs/49309606041) | 09b7d639eb6e7666070341105ef5beea987dea2c | 14/12/2026 21:30:07 | 14/12/2026 21:32:53 | success |
| SE_08 | [CI27 · main](https://github.com/DevVoid-echoi/group_8_software_engineering/actions/runs/51956941947) | bb662d04e9b9673e8765afcc195c103a25efaf49 | 26/12/2026 20:50:54 | 26/12/2026 20:52:45 | success |

SE_15 giữ nguyên 465 mục so với CI #58, thêm duy nhất docs/product-vision.md sau hạn. SE_08 giữ 248 mục qua cặp sửa và hoàn tác. 211 tệp frontend, backend, database và tests trùng nhánh deploy. Hành động CD #1 kiểm container thành công nhưng bỏ qua kiểm website thật. [Quy trình triển khai](https://github.com/DevVoid-echoi/group_8_software_engineering/blob/09b7d639eb6e7666070341105ef5beea987dea2c/.github/workflows/deploy.yml#L118-L132) cho phép thoát thành công khi thiếu cấu hình. Không có chứng cứ website đang phục vụ SHA nào. Xem timeline-M30.json, cross-R40.json và rounds-R41.json.

### Lỗi có mô tả từ trước trên kho SE_15

| PR | Nội dung đề xuất | SHA nhánh đề xuất | Giờ tạo | CI |
| --- | --- | --- | --- | --- |
| [#18](https://github.com/love2206nm/IT3180_Project/pull/18) | Cho nhân viên kho chọn shipper cùng trạm khi bàn giao | 81c9cb93e8e381be5fe72ae77cee5c75b64c10d5 | 14/12/2026 12:53:06 | 35 |
| [#29](https://github.com/love2206nm/IT3180_Project/pull/29) | Chỉ liệt kê đơn COD đủ điều kiện nộp và hỗ trợ chuyển trang | d6de1e25c35d8e33b330e52e9a575e4acd670348 | 14/12/2026 12:54:21 | 46 |
| [#17](https://github.com/love2206nm/IT3180_Project/pull/17) | Chặn nộp trùng tiền COD cho cùng một đơn | 47f38268e089cb13ed64514d206126553c035cd4 | 14/12/2026 12:52:54 | 34 |
| [#33](https://github.com/love2206nm/IT3180_Project/pull/33) | Lọc và tính tổng COD trên toàn bộ đơn khớp điều kiện | 5e6f91e64274c3c3bc0a5bee3a22164debc23208 | 14/12/2026 12:54:35 | 50 |

Cả bốn PR nhắm main ở 12d92332f5b4ca3a81aa4ec738b539dc47972949, đóng cùng ngày 14/12 lúc 18:22:28, chưa gộp. Chỉ đọc thông tin trên kho được phân công. Hai tệp staff.actions.ts và cod-settlement/page.tsx có cùng mã đối tượng ở base, CI #58 và bản chạy. PR #18 và #29 mô tả hành vi tương ứng U17/U43 và U57. Không cộng lại thành phát hiện mới. PR #17 và #33 có điều kiện khác. Xem history-urls-R51.json.

### Mức xác minh

Cả hai kho giữ V1 NOT PROVIDED và V2 AMBIGUOUS. Cần bản ghi bàn giao liên hệ nhóm, phiên bản, SHA và ngày, cùng Bug Report V1 nếu có. Chưa gắn nhãn hồi quy hay số lỗi mới trên V2. Tài liệu Git 68 trang và bài tập xây dựng 18 trang là nguồn bổ trợ. Hướng dẫn chính có nhắc nhưng không kèm đường dẫn riêng cho HD-DR05 và HD-DR09.

Phép kiểm lưu trong persisted-R38.json xác nhận 15 đơn trên CSDL thử, riêng COD U01 và U06 là 250.000 đ, U57 hiển thị 500.000 đ. SE_08 sử dụng before2, after1 và edgefix1. Bản sửa cục bộ 3b9fe637d95f2ae58bb1ad945792b3fffb5094f8 chỉ thay frontend/js/components/header.js. health49.log xác nhận dịch vụ, SHA tệp vá và phép thử áp dụng hai chiều. Không push.

Có 166/168 địa chỉ nguồn trả nội dung, gồm 156/158 trong url-audit-M32.jsonl và 10/10 bổ sung. Trong checklist có 137 lượt tham chiếu, 89 địa chỉ riêng và 87 truy cập được. Hai nguồn thiếu đã thử bằng tab riêng Chrome Tiến Nam. N3 SE_15 liên hệ dòng 9 của UR - Checklist. O54 SE_08 liên hệ dòng 54 của DR - Checklist. Xem preflight-R60.json và quality-verify58.json.
