
import HomePage from '../pages/home.f7';
import AboutPage from '../pages/about.f7';
import AboutPage2 from '../pages/about2.f7';
import AboutPage3 from '../pages/about3.f7';
import AboutPage4 from '../pages/about4.f7';
import AboutPage5 from '../pages/about5.f7';
import AboutPage6 from '../pages/about6.f7';
import AboutPage7 from '../pages/about7.f7';
import AboutPage8 from '../pages/about8.f7';
import AboutPage9 from '../pages/about9.f7';
import AboutPage10 from '../pages/about10.f7';
import AboutPage11 from '../pages/about11.f7';
import AboutPage12 from '../pages/about12.f7';
import AboutPage13 from '../pages/about13.f7';


import LeftPage1 from '../pages/left-page-1.f7';
import LeftPage2 from '../pages/left-page-2.f7';
import DynamicRoutePage from '../pages/dynamic-route.f7';
import RequestAndLoad from '../pages/request-and-load.f7';
import NotFoundPage from '../pages/404.f7';

var routes = [
  {
    path: '/',
    component: HomePage,
  },
  {
    path: '/about/',
    component: AboutPage,
  },

   {
    path: '/about2/',
    component: AboutPage2,
  },

  {
    path: '/about3/',
    component: AboutPage3,
  },

  {
    path: '/about4/',
    component: AboutPage4,
  },

  {
    path: '/about5/',
    component: AboutPage5,
  },

  {
    path: '/about6/',
    component: AboutPage6,
  },

  {
    path: '/about7/',
    component: AboutPage7,
  },

  {
    path: '/about8/',
    component: AboutPage8,
  },

  {
    path: '/about9/',
    component: AboutPage9,
  },

   {
    path: '/about10/',
    component: AboutPage10,
  },

  {
    path: '/about11/',
    component: AboutPage11,
  },

  {
    path: '/about12/',
    component: AboutPage12,
  },

    {
    path: '/about13/',
    component: AboutPage13,
  },




  {
    path: '/left-page-1/',
    component: LeftPage1,
  },
  {
    path: '/left-page-2/',
    component: LeftPage2,
  },
  {
    path: '/dynamic-route/blog/:blogId/post/:postId/',
    component: DynamicRoutePage,
  },
  {
    path: '/request-and-load/user/:userId/',
    async: function ({ router, to, resolve }) {
      // App instance
      var app = router.app;

      // Show Preloader
      app.preloader.show();

      // User ID from request
      var userId = to.params.userId;

      // Simulate Ajax Request
      setTimeout(function () {
        // We got user data from request
        var user = {
          firstName: 'Vladimir',
          lastName: 'Kharlampidi',
          about: 'Hello, i am creator of Framework7! Hope you like it!',
          links: [
            {
              title: 'Framework7 Website',
              url: 'http://framework7.io',
            },
            {
              title: 'Framework7 Forum',
              url: 'http://forum.framework7.io',
            },
          ]
        };
        // Hide Preloader
        app.preloader.hide();

        // Resolve route to load page
        resolve(
          {
            component: RequestAndLoad,
          },
          {
            props: {
              user: user,
            }
          }
        );
      }, 1000);
    },
  },
  {
    path: '(.*)',
    component: NotFoundPage,
  },
];

export default routes;