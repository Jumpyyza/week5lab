import asyncio
import random

import aiohttp


BASE_URL = "http://localhost:5000/button_click"


async def simulate_user(session, user_id):
    for _ in range(5):
        button = random.randint(1, 5)
        async with session.post(BASE_URL, data={"button": button}) as response:
            print(f"User {user_id}: Button {button} -> {response.status}")
        await asyncio.sleep(random.uniform(0.5, 2))


async def main():
    async with aiohttp.ClientSession() as session:
        users = [simulate_user(session, user_id) for user_id in range(1, 11)]
        await asyncio.gather(*users)


if __name__ == "__main__":
    asyncio.run(main())
