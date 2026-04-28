import com.tianji.auth.service.IAccountService;

public class AccountServiceImpl implements IAccountService{

    @Override
    public String login(LoginFormDTO loginFormDTO, boolean isStaff) {
        return "";
    }

    @Override
    public void logout() {

    }

    @Override
    public String refreshToken(String refreshToken) {
        return "";
    }
}