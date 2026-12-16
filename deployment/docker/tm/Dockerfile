# Copyright (c) 2024 Contributors to the Eclipse Foundation
#
# See the NOTICE file(s) distributed with this work for additional
# information regarding copyright ownership.
#
# This program and the accompanying materials are made available under
# the terms of the Apache License, Version 2.0, which is available at
# https://www.apache.org/licenses/LICENSE-2.0
#
# SPDX-License-Identifier: Apache-2.0

#Deriving the latest base image
FROM pytorch/pytorch:latest

#Labels as key value pair
LABEL Maintainer="rreisim@upv.es"
# Any working directory can be chosen as per choice like '/' or '/home' etc

ENV TZ=Europe/Madrid
RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime
RUN echo $TZ > /etc/timezone

# i have chosen /usr/app/src
WORKDIR /app

#to COPY the remote file at working directory in container
COPY . ./

ENV PYTHONUNBUFFERED=1

RUN apt-get update
RUN apt-get install python3-pip -y
RUN pip3 install pandas
RUN pip3 install neuralprophet
RUN pip3 install -r requirements.txt

# configure the container to run in an executed manner
ENTRYPOINT [ "python3" ]

CMD ["view.py" ]