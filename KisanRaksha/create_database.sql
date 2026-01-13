-- Create KisanRaksha Database
CREATE DATABASE kisanraksha
    WITH
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'English_India.1252'
    LC_CTYPE = 'English_India.1252'
    LOCALE_PROVIDER = 'libc'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1
    IS_TEMPLATE = False;

-- Grant permissions
GRANT TEMPORARY, CONNECT ON DATABASE kisanraksha TO PUBLIC;

GRANT ALL ON DATABASE kisanraksha TO kisan_admin;

GRANT ALL ON DATABASE kisanraksha TO postgres;