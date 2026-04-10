from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Medicine',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('med_code',    models.CharField(max_length=20, unique=True, verbose_name='รหัสยา')),
                ('name',        models.CharField(max_length=150, verbose_name='ชื่อยา')),
                ('category',    models.CharField(max_length=50, choices=[('ยาแก้ปวด','ยาแก้ปวด'),('ยาปฏิชีวนะ','ยาปฏิชีวนะ'),('ยาลดความดัน','ยาลดความดัน'),('ยาเบาหวาน','ยาเบาหวาน'),('ยาหัวใจ','ยาหัวใจ'),('วิตามิน','วิตามิน'),('ยาแก้แพ้','ยาแก้แพ้'),('ยาระบบทางเดินอาหาร','ยาระบบทางเดินอาหาร')], verbose_name='หมวดหมู่')),
                ('unit',        models.CharField(max_length=20, choices=[('เม็ด','เม็ด'),('แคปซูล','แคปซูล'),('ขวด','ขวด'),('หลอด','หลอด'),('ซอง','ซอง'),('กล่อง','กล่อง')], verbose_name='หน่วย')),
                ('stock',       models.PositiveIntegerField(verbose_name='จำนวนคงเหลือ')),
                ('price',       models.DecimalField(max_digits=10, decimal_places=2, verbose_name='ราคาต่อหน่วย (บาท)')),
                ('supplier',    models.CharField(max_length=100, verbose_name='บริษัทผู้ผลิต/จำหน่าย')),
                ('expire_date', models.DateField(verbose_name='วันหมดอายุ')),
                ('status',      models.CharField(max_length=20, choices=[('พร้อมใช้','พร้อมใช้'),('ใกล้หมด','ใกล้หมด'),('หมดสต็อก','หมดสต็อก')], default='พร้อมใช้', verbose_name='สถานะ')),
                ('note',        models.TextField(blank=True, verbose_name='หมายเหตุ')),
            ],
            options={'verbose_name': 'ยา', 'verbose_name_plural': 'รายการยาทั้งหมด', 'ordering': ['med_code']},
        ),
    ]
