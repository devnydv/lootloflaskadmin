from lootloadmin import app
from flask import render_template, request, Response, redirect, url_for
from lootloadmin.links.storesdata import get_links, get_one_link, add_link_data, update_link_data, delete_link_data

@app.route('/links')
def links():
    alldata, error = get_links()  # Call the get_links function to fetch link data
    return render_template('links.html', links=alldata.get_json())


@app.route('/links/add', methods=['GET', 'POST'])
def add_link():
    if request.method == 'POST':
        # Handle form submission
        link_name = request.form.get('link_name')
        icon_url = request.form.get('icon_url')
        # Here you can add logic to save the new link to the database
        # For now, we'll just return a success message
        add_link_data(link_name, icon_url)
        return redirect(url_for('links'))
    return render_template('add-link.html')

@app.route('/links/update/<link_id>', methods=['GET', 'POST'])
def edit_link(link_id):
    if request.method == 'POST':
        # Handle form submission
        link_name = request.form.get('link_name')
        icon_url = request.form.get('icon_url')
        # Here you can add logic to update the link in the database
        # For now, we'll just return a success message
        update_link_data(link_id, link_name, icon_url)
        return redirect(url_for('links'))
    onedata, error = get_one_link(link_id)  # Call the get_one_link function to fetch link data
    return render_template('edit-link.html', link=onedata.get_json())

@app.route('/links/delete/<link_id>', methods=['GET', 'POST'])
def delete_link(link_id):
    # Here you can add logic to delete the link from the database
    # For now, we'll just return a success message
    # You can implement the actual deletion logic as needed
    delete_link_data(link_id)
    return redirect(url_for('links'))