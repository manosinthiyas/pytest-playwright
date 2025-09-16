from playwright.sync_api import Playwright
ordersPayload={"orders":
                   [{"country": "India",
                     "productOrderedId": "68a961459320a140fe1ca57a"}]}

class APIUtils:
    def get_token(self,playwright:Playwright,user_credential):
        user_email=user_credential["username"]
        user_password=user_credential["password"]
        api_request_login=playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response=api_request_login.post("/api/ecom/auth/login",
                                        data={"userEmail": user_email,
                                              "userPassword": user_password})

        assert response.ok
        print(response.json())
        responseBody=response.json()
        return responseBody["token"]
    def create_order(self,playwright:Playwright,user_credential):
        token=self.get_token(playwright,user_credential)
        api_request_context=playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response=api_request_context.post("/api/ecom/order/create-order",
                                          data=ordersPayload,
                                          headers={"authorization":token,
                                                   "Content-Type":"application/json"
                                                   })
        print(response.json())
        responseBody=response.json()
        orderID= responseBody["orders"][0]
        return orderID

