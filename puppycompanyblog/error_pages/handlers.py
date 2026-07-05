from flask import Blueprint, render_template
error_pages= Blueprint('error_pages',__name__)

@error_pages.app_errorhandler(404) 
#not route but built in function for an error route IF ERROR IS 404
def error_404(error):
    return render_template('error_pages/404.html'), 404
# html is not created in the templates folder, but inside the error_pages folder inside templates folder

@error_pages.app_errorhandler(403) 
# forbidden access , not authorized to
def error_403(error):
    return render_template('error_pages/403.html'), 403