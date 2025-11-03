from requests import Response
from requests_toolbelt import MultipartEncoder
from api.client import APIClient
from api.models.requests import CreateAdRequest, UpdateAdRequest
from api.models.responses import CreateAndUpdateAdResponse, DeleteAdResponse, UpdateAnAuthAdResponse


class AdvertisementAPI(APIClient):
    def __init__(self, client:APIClient):
        self.client = client

    def create_ad(self, ad_data: CreateAdRequest) -> CreateAndUpdateAdResponse:
        multipart_data = MultipartEncoder(
            fields={'name': str(ad_data.name),
                    'description': str(ad_data.description),
                    'price': str(ad_data.price),
                    'category': str(ad_data.category),
                    'condition': str(ad_data.condition),
                    'city': str(ad_data.city),
                    'image': str(ad_data.image)})

        headers = {'Content-Type': multipart_data.content_type,}
        response = self.client.post('api/create-listing',data=multipart_data,headers=headers)
        response.raise_for_status()
        response_data = response.json()
        normalized_data = self._normalize_response_data(response_data)
        return CreateAndUpdateAdResponse(**normalized_data)

    '''Метод отвечает за нормализацию данных ответа перед созданием Pydantic модели'''
    def _normalize_response_data(self, data: dict) -> dict:
        normalized = data.copy()

        if normalized.get('isFavorite') is None:
            normalized['isFavorite'] = False

        for img_field in ['img1', 'img2', 'img3']:
            if normalized.get(img_field) is None:
                normalized[img_field] = None

        return normalized

    def update_ad(self, ad_id:int, update_data: UpdateAdRequest) -> CreateAndUpdateAdResponse:
        update_dict = update_data.model_dump(exclude_none=True)
        fields={}
        for key, value in update_dict.items():
            if value is not None:
                fields[key] = str(value)

        multipart_data = MultipartEncoder(fields=fields)
        headers = {'Content-Type': multipart_data.content_type,}

        response = self.client.patch(f'api/update-offer/{ad_id}',data=multipart_data,headers=headers)
        response.raise_for_status()
        return CreateAndUpdateAdResponse(**response.json())

    def try_update_other_user_ad(self, ad_id: int, update_data: UpdateAdRequest) -> Response:
        update_dict = update_data.model_dump(exclude_none=True)
        fields = {}
        for key, value in update_dict.items():
            if value is not None:
                fields[key] = str(value)

        multipart_data = MultipartEncoder(fields=fields)
        headers = {'Content-Type': multipart_data.content_type}

        response = self.client.patch(f'api/update-offer/{ad_id}', data=multipart_data, headers=headers)
        return response

    def delete_ad(self, del_id:int) -> DeleteAdResponse:
        response = self.client.delete(f'api/listings/{del_id}')
        response.raise_for_status()
        return DeleteAdResponse(**response.json())