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

from mysql_conf import *
from random import randint

def getServiceComponents():
	query = (serviceComponent.select(serviceComponent.id,serviceComponent.service_id,service.name,serviceComponent.name).join(service)).dicts()
	dict = []
	for q in query:
		dict.append(q)
	return dict

def getResources(comp,curr,hist):
	dataCPU = []
	dataRAM = []
	query = data.select().where((data.servicecomponent_id==comp['id']) & (data.timestamp >= hist) & (data.timestamp < curr))
	for q in query:
		dataCPU.append([q.timestamp,q.cpu+randint(0,1)])
		dataRAM.append([q.timestamp,q.ram+randint(0,1)])
	return dataCPU,dataRAM

def setMetrics(values):
	for val in values:
		try:
			data.get(
        		(data.service_id == val['service_id']) &
        		(data.servicecomponent_id == val['servicecomponent_id']) &
				(data.timestamp == val['timestamp'])
			)
		except data.DoesNotExist:
			data.create(**val)
			continue
		data.update(**val).where(
			data.service_id==val['service_id'],
			data.servicecomponent_id==val['servicecomponent_id'],
			data.timestamp==val['timestamp'],
			data.real == val['real']
		).execute()