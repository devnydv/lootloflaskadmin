from lootloadmin import app
from flask import render_template, request, Response, redirect, url_for
from lootloadmin.prod_typ.storesdata import get_links, get_one_link, add_link_data, update_link_data, delete_link_data




@app.route('/types')
def prod_typ():
    alldata, error = get_links()  # Call the get_links function to fetch link data
    return render_template('prod.html', types=alldata.get_json())


@app.route('/types/add', methods=['GET', 'POST'])
def add_type():
    if request.method == 'POST':
        # Handle form submission
        type_name = request.form.get('type_name')
        icon_url = request.form.get('icon_url')
        # Here you can add logic to save the new type to the database
        # For now, we'll just return a success message``
        add_link_data(type_name, icon_url)
        return redirect(url_for('types'))
    return render_template('add-type.html')

@app.route('/types/update/<type_id>', methods=['GET', 'POST'])
def edit_type(type_id):
    if request.method == 'POST':
        # Handle form submission
        type_name = request.form.get('type_name')
        icon_url = request.form.get('icon_url')
        # Here you can add logic to update the type in the database
        # For now, we'll just return a success message
        update_link_data(type_id, type_name, icon_url)
        return redirect(url_for('types'))
    onedata, error = get_one_link(type_id)  # Call the get_one_link function to fetch type data
    return render_template('edit-type.html', type=onedata.get_json())

@app.route('/types/delete/<type_id>', methods=['GET', 'POST'])
def delete_type(type_id):
    # Here you can add logic to delete the type from the database
    # For now, we'll just return a success message
    # You can implement the actual deletion logic as needed
    delete_link_data(type_id)
    return redirect(url_for('types'))