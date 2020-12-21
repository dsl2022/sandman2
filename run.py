from sandman2 import get_app

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

app = get_app('sqlite+pysqlite:///tests/data/db.sqlite3')

def main():
    app.run(debug=True)


if __name__ == '__main__':
    main()
