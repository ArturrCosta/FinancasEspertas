from app.database import supabase


resultado = supabase.table("gastos").select("*").execute()

print(resultado.data)