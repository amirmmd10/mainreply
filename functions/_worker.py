# فقط برای فعال کردن Pages Functions
# بات با polling در پس‌زمینه اجرا می‌شه
export async def on_request(request):
    return Response("Bot is running with APScheduler! Check logs.") 