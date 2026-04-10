from django.db import models

CATEGORY_CHOICES = [
    ('ยาแก้ปวด', 'ยาแก้ปวด'),
    ('ยาปฏิชีวนะ', 'ยาปฏิชีวนะ'),
    ('ยาลดความดัน', 'ยาลดความดัน'),
    ('ยาเบาหวาน', 'ยาเบาหวาน'),
    ('ยาหัวใจ', 'ยาหัวใจ'),
    ('วิตามิน', 'วิตามิน'),
    ('ยาแก้แพ้', 'ยาแก้แพ้'),
    ('ยาระบบทางเดินอาหาร', 'ยาระบบทางเดินอาหาร'),
]

UNIT_CHOICES = [
    ('เม็ด', 'เม็ด'),
    ('แคปซูล', 'แคปซูล'),
    ('ขวด', 'ขวด'),
    ('หลอด', 'หลอด'),
    ('ซอง', 'ซอง'),
    ('กล่อง', 'กล่อง'),
]

STATUS_CHOICES = [
    ('พร้อมใช้', 'พร้อมใช้'),
    ('ใกล้หมด', 'ใกล้หมด'),
    ('หมดสต็อก', 'หมดสต็อก'),
]


class Medicine(models.Model):
    med_code   = models.CharField(max_length=20, unique=True, verbose_name='รหัสยา')
    name       = models.CharField(max_length=150, verbose_name='ชื่อยา')
    category   = models.CharField(max_length=50, choices=CATEGORY_CHOICES, verbose_name='หมวดหมู่')
    unit       = models.CharField(max_length=20, choices=UNIT_CHOICES, verbose_name='หน่วย')
    stock      = models.PositiveIntegerField(verbose_name='จำนวนคงเหลือ')
    price      = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='ราคาต่อหน่วย (บาท)')
    supplier   = models.CharField(max_length=100, verbose_name='บริษัทผู้ผลิต/จำหน่าย')
    expire_date = models.DateField(verbose_name='วันหมดอายุ')
    status     = models.CharField(max_length=20, choices=STATUS_CHOICES, default='พร้อมใช้', verbose_name='สถานะ')
    note       = models.TextField(blank=True, verbose_name='หมายเหตุ')

    class Meta:
        verbose_name = 'ยา'
        verbose_name_plural = 'รายการยาทั้งหมด'
        ordering = ['med_code']

    def __str__(self):
        return f"{self.med_code} - {self.name}"
