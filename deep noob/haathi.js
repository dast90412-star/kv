jQuery(document).ready(function ($) {
    $('.counter-wrapper li').each(function () {
        let $this = $(this);
        jQuery({ counter: 0 }).animate({ counter: $this.attr('data-stop') }, {
            duration: 2500,
            easing: 'swing',
            step: function (now) {
                $this.find('.count-text').text(Math.ceil(now));
            }
        });
    });
})