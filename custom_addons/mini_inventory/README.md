Mini Inventory

โมดูลตัวอย่างขนาดเล็กสำหรับจัดการสินค้าพื้นฐานและการเคลื่อนไหวสต็อก

ฟีเจอร์หลัก
- สร้าง/จัดการสินค้า (`mini.product`) และหมวดหมู่ (`mini.category`)
- บันทึกการเคลื่อนไหวสต็อกเป็น `mini.stock.move` (in / out)
- คำนวณยอดคงเหลือ (`qty_on_hand`) และมูลค่าสต็อก (`stock_value`)
- ปุ่ม `Reorder` สำหรับสร้าง stock move อัตโนมัติเมื่อสินค้าต่ำกว่าจุดสั่งซื้อ
- Dashboard (transient model) แสดงสรุปยอดสินค้า
- รายงาน PDF (QWeb) สำหรับ Stock Report

เมนูหลัก
- Mini Inventory -> Products
- Mini Inventory -> Stock Moves
- Mini Inventory -> Dashboard

การรันทดสอบ (ตัวอย่าง)

```fish
# สร้างฐานข้อมูลทดสอบและรัน tests ของโมดูล
docker-compose run --rm odoo odoo-bin -d test_db --init=mini_inventory --test-enable --stop-after-init
```

หมายเหตุการพัฒนา
- โค้ดหลักอยู่ใน `models/` (`product.py`, `stock_move.py`, `dashboard.py`)
- views อยู่ใน `views/` และรายงานใน `reports/`
- ควรเติม README นี้ด้วย screenshot และกรณีทดสอบเพิ่มเติมก่อนนำไปเป็นผลงานอย่างเป็นทางการ
