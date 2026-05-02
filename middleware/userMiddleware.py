"""这段代码是一个自定义的 Django 中间件，用于检查用户是否已经登录。让我解释一下：

导入必要的模块：

MiddlewareMixin：这是一个在 Django 中编写中间件时应该继承的类。它提供了一些默认的中间件行为，使你可以定义自己的中间件方法而不必实现所有可能的中间件方法。
render 和 redirect：这些函数来自 django.shortcuts 模块，用于渲染模板和重定向用户的浏览器。
定义 UserMiddleware 类：这是一个自定义的中间件类，用于检查用户是否已经登录。

process_request 方法：

当每个请求进入 Django 时，process_request 方法被调用。
它检查请求的路径是否是 '/app/login/' 或 '/app/register/'，如果是，则不做任何操作，直接返回 None。
如果路径不是登录或注册页面，并且用户未登录（即 session 中没有 'username'），则重定向用户到登录页面。
如果用户已经登录，则不做任何操作，返回 None。
process_view 和 process_response 方法：

process_view 方法在视图函数被调用之前被调用，但在 process_request 方法之后。
process_response 方法在视图函数返回响应后被调用。
在这个中间件中，process_view 和 process_response 方法没有实际操作，所以它们只是简单地返回 None 或响应。
这些方法在中间件中的使用是可选的，具体取决于你的需求。
共三个中间件
"""
from django.utils.deprecation import MiddlewareMixin
from django.shortcuts import render,redirect

class UserMiddleware(MiddlewareMixin):
    def process_request(self, request): #请求之前
        path = request.path_info
        if path == '/app/login/' or path == '/app/register/':
            return None
        else:
            if not request.session.get('username'):
                return redirect('/app/login/')
            else:
                return None


    def process_view(self,request,callback,callback_args,callback_kwargs):#view和路由之间
        pass

    def process_response(self,request,response):#响应中间键
        return response