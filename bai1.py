inventory_stock = 100
total_revenue = 0.0
menu  = """
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4):
"""
def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm")
    print(f"Tồn kho hiện tại:{inventory_stock}")
def process_sale(quantity):
    global inventory_stock
    if quantity > inventory_stock:
        print("Hiện tại không đủ hàng")
        return False
    return True
def calculate_final_price(quantity, price):
    global inventory_stock, total_revenue
    discount = 0
    total = quantity*price
    
    if total >= 1000:
        discount = total * 0.1
    vat = (total - discount) * 0.08
    finaltotal = total-discount+vat
    inventory_stock -= quantity
    total_revenue += finaltotal
    bill = f"""
    -> Hóa đơn chi tiết:
    Số lượng:{quantity} | Đơn giá:{price}
    Tạm tính: {total}
    Giảm giá (10%): ${discount}
    Thuế VAT (8%): ${vat}
    Tổng thanh toán: ${finaltotal}
    Đã bán thành công!
    """
    print(bill)        
        
def print_report():  
    global inventory_stock, total_revenue
    print(f"""
          Tồn kho hiện tại :{inventory_stock} sản phẩm
          TỔng doanh thu: {total_revenue}
          """) 
     
while True:
    print(menu)
    select = int( input("Chọn chức năng:"))
    if select == 1:
        print("---NHẬP HÀNG---")
        amount=int(input("Nhập số lượng hàng muốn thêm:"))
        add_stock(amount)
       
            
    elif select ==2:
         quantity = int(input("Nhập số lượng sản phẩm muốn mua"))
         price = int(input("Nhập đơn giá"))
         if process_sale(quantity):
             calculate_final_price(quantity, price)
             
    elif select ==3:
         print("---BÁO CÁO KINH DOANH---")
         print_report()
    elif select ==4:
         print("Thoát chương trình thành công")
         break
    else:
        print("Vui lòng chọn đúng chức năng") 
    
    
     