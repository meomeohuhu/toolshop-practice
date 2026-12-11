# Toolshop Practice - Buổi 1

Bài thực hành Page Object Model với Python 3.12, pytest và Playwright.

Cài đặt bằng Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
Copy-Item .env.example .env
python tools/doctor.py
pytest tests/buoi1
```

Cấu hình URL qua BASE_URL, API_URL và ROUTE_PREFIX trong .env; biến môi trường trong terminal được ưu tiên. Không commit .env.

- pages/: locator và thao tác của từng trang.
- tests/buoi1/test_b1_spaghetti.py: 4 test mẫu trước khi áp dụng POM.
- tests/buoi1/test_b1_pom.py: 9 trường hợp kiểm thử B1.1-B1.7, gồm hai chiều sắp xếp giá.
- B1.8: đếm product-name để đối chiếu số vị trí cần sửa trước và sau POM; không có test bổ sung.

Repo cá nhân: https://github.com/letrungviet2005/toolshop-practice.

Remote `origin` trỏ đến repo cá nhân; `lop` trỏ đến repo lớp.
Nhánh bài giải của lớp có tại `lop/bai-giai`. Cập nhật riêng bài buổi 1 theo hướng dẫn:

```powershell
git fetch lop
git diff HEAD lop/bai-giai -- pages tests/buoi1/test_b1_pom.py
git checkout lop/bai-giai -- pages tests/buoi1/test_b1_pom.py
```

## Buổi 3: BDD và GitHub Actions

`tests/buoi3/features/search.feature` có 3 dòng Examples (`pliers`, `hammer`,
`saw`) và một kịch bản tìm kiếm rỗng. `cart.feature` có hai dòng Examples:
`Combination Pliers / 1`, `Claw Hammer / 3`. Step definition trong
`tests/buoi3/test_b3_bdd.py` gọi Page Object và kiểm tên sản phẩm, tiền dòng,
tổng giỏ hàng. `target_fixture` truyền trang sản phẩm và đơn giá giữa các bước.

```powershell
pytest tests/buoi3 -v
```

Kết quả trên Toolshop PROD, Windows, Python 3.12.10, Chromium, ngày 11/12/2026:

```text
collected 6 items
6 passed in 40.76s
```

Workflow `.github/workflows/ci.yml` chạy khi push `main`, mở/cập nhật Pull Request
và chạy thủ công. Ba job `test (chromium)`, `test (firefox)`, `test (webkit)`
chạy các bài đã hoàn thành (`tests/buoi1 tests/buoi3`) trên Toolshop Docker riêng.
`fail-fast: false` giữ các job khác chạy khi một job lỗi. Mỗi job lưu artifact
`report-<browser>` gồm `report.html` và trace/screenshot của test lỗi trong
`test-results/`, giữ 7 ngày. Mở trace đã tải bằng `playwright show-trace <trace.zip>`.

[Các lượt CI](https://github.com/letrungviet2005/toolshop-practice/actions/workflows/ci.yml)
ghi trạng thái thực tế của từng nhánh; badge dưới đây theo dõi `main` sau khi merge.

[![CI](https://github.com/letrungviet2005/toolshop-practice/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/letrungviet2005/toolshop-practice/actions/workflows/ci.yml)
