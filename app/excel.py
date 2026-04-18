import pandas as pd
from sqlalchemy.orm import Session
from erp_backend.app.database import SessionLocal
from erp_backend.app.models.supplier import Supplier

# ✅ Correct file path (IMPORTANT)
file_path = r"M:\PROJECT\DS - Material.xlsx"

# ✅ Read Excel
df = pd.read_excel(file_path)

# ✅ Normalize column names (FIXES YOUR ERROR)
df.columns = df.columns.str.strip().str.lower()

# 🔍 Debug (optional - you can remove later)
print("COLUMNS:", df.columns.tolist())

# ✅ DB session
db: Session = SessionLocal()

for _, row in df.iterrows():
    email = str(row.get("e-mail address", ""))

    # 🔍 check duplicate
    existing = db.query(Supplier).filter(Supplier.email == email).first()

    if existing:
        continue  # skip if already exists

    supplier = Supplier(
        client=str(row.get("client", "")),
        purchasing_group=str(row.get("purchasing group", "")),
        description=str(row.get("description of purchasing group", "")),
        phone=str(row.get("telephone number of purchasing group", "")),
        fax=str(row.get("fax number", "")),
        extension=str(row.get("extension", "")),
        email=email
    )

    db.add(supplier)

# ✅ Commit changes
db.commit()
db.close()

print("Excel data imported successfully 🚀")