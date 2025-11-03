import allure
import pytest

from api.models.requests import UpdateAdRequest, CreateAdRequest
from api.models.responses import CreateAndUpdateAdResponse, DeleteAdResponse, UpdateAnAuthAdResponse


class TestAd:
    @allure.title('Создание объявление во всех существующих категориях')
    @pytest.mark.parametrize("category", [
        "Садоводство",
        "Авто",
        "Книги",
        "Хобби",
        "Технологии"
    ])
    def test_successful_create_ad(self, sample_ad_data, authenticated_ads_api, category):
        with allure.step(f"Подготовка данных для категории '{category}'"):
            test_data = sample_ad_data.model_copy()
            test_data.category = category

            allure.attach(
                str(test_data.model_dump()),
                name=f"Данные для категории '{category}'",
                attachment_type=allure.attachment_type.JSON
            )

        with allure.step(f"Создание объявления в категории '{category}'"):
            created_ad = authenticated_ads_api.create_ad(test_data)

            allure.attach(
                str(created_ad.model_dump()),
                name=f"Созданное объявление в категории '{category}'",
                attachment_type=allure.attachment_type.JSON
            )

        with allure.step("Валидация ответа"):
            assert isinstance(created_ad, CreateAndUpdateAdResponse)
            assert created_ad.id is not None
            assert created_ad.name == sample_ad_data.name
            assert created_ad.price == sample_ad_data.price
            assert created_ad.category == category

    @allure.title('Обновление объявления по всем существующим полям')
    def test_update_ad(self, temporary_ad, authenticated_ads_api):

        order_id = temporary_ad.id
        original_name = temporary_ad.name
        original_price = temporary_ad.price
        original_category = temporary_ad.category
        original_condition = temporary_ad.condition
        original_city = temporary_ad.city
        original_description = temporary_ad.description

        new_name = 'Новое объявление'
        new_price = original_price + 100
        new_category = 'Садоводство' if original_category != 'Садоводство' else 'Авто'
        new_condition = 'Б/у' if original_condition != 'Б/у' else 'Новый'
        new_city = 'Москва' if original_city != 'Москва' else 'Санкт-Петербург'
        new_description = 'Это обновленное описание объявления с новым содержанием.'


        with allure.step('Подготовка данных для объявления'):
            update_data = UpdateAdRequest(
                name=new_name,
                category=new_category,
                condition=new_condition,
                city=new_city,
                description=new_description,
                price=new_price
            )
            allure.attach(
                str(update_data.model_dump()),
                name="Данные для обновления",
                attachment_type=allure.attachment_type.JSON
            )
        with allure.step(f"Обновленное объявление с ID: {order_id}"):
            updated_ad = authenticated_ads_api.update_ad(order_id, update_data)

            allure.attach(
                str(updated_ad.model_dump()),
                name="Обновленное объявление",
                attachment_type=allure.attachment_type.JSON
            )
        with allure.step("Валидация обновления"):
            assert isinstance(updated_ad, CreateAndUpdateAdResponse)
            assert updated_ad.id == order_id
            assert updated_ad.name == new_name
            assert updated_ad.price == new_price
            assert updated_ad.category == new_category
            assert updated_ad.condition == new_condition
            assert updated_ad.city == new_city
            assert updated_ad.description == new_description

    @allure.title('Попытка редактирования чужого объявления')
    def test_update_other_user_ad_should_fail(self, temporary_ad, another_authenticated_ads_api):
        order_id = temporary_ad.id
        original_name = temporary_ad.name
        new_name = 'Попытка чужого редактирования'

        with allure.step('Подготовка данных для изменения обновления'):
            update_data = UpdateAdRequest(
                name=new_name,
                category=temporary_ad.category,
                condition=temporary_ad.condition,
                city=temporary_ad.city,
                description=temporary_ad.description,
                price=temporary_ad.price
            )

        with allure.step(f"Попытка обновления чужого объявления ID: {order_id} другим пользователем"):
            update_an_auth_ad = another_authenticated_ads_api.try_update_other_user_ad(order_id, update_data)

            allure.attach(
                f"Status Code: {update_an_auth_ad.status_code}\nResponse: {update_an_auth_ad.text}",
                name="Ответ при попытке редактирования чужого объявления",
                attachment_type=allure.attachment_type.TEXT
            )

        with allure.step("Проверка, что редактирование запрещено"):
            assert update_an_auth_ad.status_code == 401
            assert 'Оффер не найден или у вас нет прав на его редактирование' in update_an_auth_ad.text


    @allure.title('Удаление объявления')
    def test_del_ad_success(self, temporary_ad, authenticated_ads_api):
        order_id = temporary_ad.id
        del_ad = authenticated_ads_api.delete_ad(order_id)
        allure.attach(
            str(del_ad.model_dump()),
            name='Ответ API при удалении объявления',
            attachment_type=allure.attachment_type.JSON
        )
        with allure.step('Валидация ответа при удалении объявления'):
            assert isinstance(del_ad, DeleteAdResponse)
            assert del_ad.message == "Объявление удалено успешно"







