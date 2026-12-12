select version();

create database url_shortner;
show databases;
use url_shortner;

create table urls (id int auto_increment primary key,
short_code varchar(20) unique not null,
original_url text not null,
created_at timestamp default current_timestamp);

describe urls;