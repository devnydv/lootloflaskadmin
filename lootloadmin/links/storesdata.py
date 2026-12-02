from flask import Flask, jsonify
from config import supabase

def get_links():
    try:
        response = supabase.table("links").select("*, store(store_name)").execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    


def get_one_link(link_id):
    try:
        response = supabase.table("links").select("*").eq("id", link_id).execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    
def add_link_data(store_name, icon_url):
    try:
        response = supabase.table("links").insert({"store_name": store_name, "store_icon": icon_url}).execute()
        return jsonify(response.data), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def update_link_data(store_id, store_name, icon_url):
    try:
        response = supabase.table("links").update({"store_name": store_name, "store_icon": icon_url}).eq("id", store_id).execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def delete_link_data(store_id):
    try:
        response = supabase.table("links").delete().eq("id", store_id).execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500