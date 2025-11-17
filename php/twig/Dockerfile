FROM php:8.1-apache

RUN apt-get update && apt-get install -y \
    git \
    unzip \
    && a2enmod rewrite \
    && rm -rf /var/lib/apt/lists/*

RUN pecl channel-update pecl.php.net && pecl install xdebug && docker-php-ext-enable xdebug

COPY xdebug.ini /usr/local/etc/php/conf.d/docker-php-ext-xdebug.ini

COPY --from=composer:latest /usr/bin/composer /usr/bin/composer

WORKDIR /var/www/html

COPY composer.json ./

RUN composer install --no-scripts --no-autoloader

COPY . .

RUN composer dump-autoload --optimize