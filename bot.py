import os
import asyncio
import re
from telethon import TelegramClient
from datetime import datetime

# ===== قراءة البيانات من متغيرات البيئة (للسلامة) =====
API_ID = int(os.environ.get('API_ID', 33523429))  # قيمة افتراضية إن لم توجد
API_HASH = os.environ.get('API_HASH', 'b293c850e6e916d7a840ac6a5ac0ad09')
GROUP_ID = int(os.environ.get('GROUP_ID', -1003270915951))
SESSION_NAME = 'ahmed_wad_railway'

async def run_wad_cycle(client, cycle_number):
    print(f"\n{'='*50}")
    print(f"🌀 الدورة رقم: {cycle_number}")
    print(f"{'='*50}")

    # 1) إرسال الأوامر
    print("\n📤 إرسال الأوامر الثلاثة:")
    commands = ['بخشيش', 'راتب', 'فلوسي']
    for cmd in commands:
        print(f"   ↗️  {cmd}")
        await client.send_message(GROUP_ID, cmd)
        await asyncio.sleep(2)
    print("   ✅ تم إرسال الأوامر")

    # انتظار رد بوت وعد
    print("\n⏳ انتظار 5 ثواني لبوت وعد...")
    await asyncio.sleep(5)

    # 2) البحث عن آخر رد لبوت وعد
    print("🔍 جاري البحث عن آخر رد لبوت وعد...")
    found_money = 0
    try:
        messages = await client.get_messages(GROUP_ID, limit=5)
        for msg in messages:
            if msg.text and 'فلوسك' in msg.text and 'ريال' in msg.text:
                print(f"   🎯 وجدت رداً: {msg.text[:50]}...")
                match = re.search(r'`(\d+)`', msg.text)
                if match:
                    found_money = int(match.group(1))
                    print(f"   💰 المبلغ: {found_money:,} ريال")
                    break
    except Exception as e:
        print(f"   ⚠️  خطأ في قراءة الرسائل: {e}")

    # 3) إرسال الاستثمار
    if found_money > 0:
        print(f"   ↗️  إرسال استثمار {found_money}")
        await client.send_message(GROUP_ID, f"استثمار {found_money}")
        print(f"   ✅ تم الاستثمار")
    else:
        print("   ❌ لم يتم العثور على مبلغ للاستثمار")

    # 4) انتظار 11 دقيقة
    print(f"\n⏳ انتظار 11 دقيقة للدورة القادمة...")
    await asyncio.sleep(660)

async def main():
    print("=" * 60)
    print("🤖 بوت وعد - جاهز للتشغيل على Railway")
    print("=" * 60)

    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    await client.start()
    print("\n✅ تم الاتصال بالتليجرام بنجاح")
    me = await client.get_me()
    print(f"👤 الحساب: {me.first_name}")

    print("\n🔄 بدأ النظام التلقائي...")
    cycle = 1
    try:
        while True:
            await run_wad_cycle(client, cycle)
            cycle += 1
    finally:
        await client.disconnect()

if __name__ == '__main__':
    asyncio.run(main())