from core.database import supabase

print("✅ Connected to Supabase!")

response = supabase.table("profiles").select("*").execute()

print(response)